"""
Visões e ViewSets do Módulo de Usuários (RF008, RS001)
"""
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.decorators import action

from nucleo.permissoes import PermissaoAdministrador, PermissaoOrgaoOuAdministrador
from .modelos import Usuario
from .serializadores import (
    SerializadorUsuario,
    SerializadorLogin,
    SerializadorValidacaoTOTP,
    SerializadorCadastroPublico,
    SerializadorCadastroServidor
)
from .servicos import ServicoUsuario
from nucleo.autenticacao_jwt import ServicoTokenJWT
from aplicacoes.moradores.modelos import Morador, HistoricoMorador
from aplicacoes.areas_risco.modelos import AreaRisco


class VisaoLogin(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializador = SerializadorLogin(data=request.data)
        serializador.is_valid(raise_exception=True)
        servico = ServicoUsuario()
        resultado = servico.autenticar(
            identificador=serializador.validated_data['identificador'],
            senha_plana=serializador.validated_data['senha']
        )
        return Response(resultado, status=status.HTTP_200_OK)


class VisaoValidarSegundoFator(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializador = SerializadorValidacaoTOTP(data=request.data)
        serializador.is_valid(raise_exception=True)
        servico = ServicoUsuario()
        resultado = servico.validar_segundo_fator(
            token_temporario=serializador.validated_data['token_temporario'],
            codigo_totp=serializador.validated_data['codigo_totp']
        )
        return Response(resultado, status=status.HTTP_200_OK)


class ConjuntoVisaoUsuario(ModelViewSet):
    """
    ViewSet para Gestão de Usuários e Perfis (RF008).
    Leitura para administradores e órgãos responsáveis; modificações por administradores.
    """
    queryset = Usuario.objects.all().order_by('nome_completo')
    serializer_class = SerializadorUsuario

    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'perfil_atual']:
            return [PermissaoOrgaoOuAdministrador()]
        return [PermissaoAdministrador()]

    def perform_create(self, serializer):
        servico = ServicoUsuario()
        dados = serializer.validated_data
        usuario_criado = servico.cadastrar_usuario(dados=dados, autor=self.request.user)
        serializer.instance = usuario_criado

    def destroy(self, request, *args, **kwargs):
        """Bloqueia exclusão física conforme regra do RF008."""
        return Response(
            {'mensagem': 'Usuários não podem ser excluídos. Utilize a alternância de situação (inativação).'},
            status=status.HTTP_400_BAD_REQUEST
        )

    @action(detail=True, methods=['post'], url_path='alternar-situacao')
    def alternar_situacao(self, request, pk=None):
        servico = ServicoUsuario()
        usuario_atualizado = servico.alternar_situacao(usuario_id=int(pk))
        return Response(SerializadorUsuario(usuario_atualizado).data, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='perfil-atual', permission_classes=[IsAuthenticated])
    def perfil_atual(self, request):
        return Response(SerializadorUsuario(request.user).data)


# -------------------------------------------------------------------------
# Cadastro público de usuários (perfil Morador)
# -------------------------------------------------------------------------
class VisaoCadastroUsuario(APIView):
    """
    Permite que novos usuários se cadastrem no sistema.
    Apenas perfis que **não** são 'orgao_responsavel' ou 'administrador' são aceitos
    (essas restrições permanecem na camada de serviço).
    """
    permission_classes = [AllowAny]   # acesso livre

    def post(self, request):
        serializer = SerializadorCadastroPublico(data=request.data)
        serializer.is_valid(raise_exception=True)
        dados = serializer.validated_data

        nome_completo = dados['nome_completo']
        cpf = dados['cpf']
        email = dados['email']
        celular = dados['celular']
        senha = dados['senha']
        perfil = dados.get('perfil', 'morador')

        servico = ServicoUsuario()
        dados_usuario = {
            'nome_completo': nome_completo,
            'cpf': cpf,
            'email': email,
            'celular': celular,
            'senha': senha,
            'perfil': perfil
        }
        usuario_criado = servico.cadastrar_usuario(dados=dados_usuario, autor=None)

        # Se for morador, inicializa o perfil de morador e vínculo com área de risco
        if perfil == 'morador':
            area_id = dados.get('area_risco_id')
            area = None
            if area_id:
                area = AreaRisco.objects.filter(id=area_id, situacao='Ativa').first()
            if not area:
                area = AreaRisco.objects.filter(situacao='Ativa').first()

            if area:
                morador = Morador.objects.create(
                    usuario=usuario_criado,
                    cpf=cpf,
                    nome_completo=nome_completo,
                    celular=celular,
                    cep=dados.get('cep', '57000-000'),
                    logradouro=dados.get('logradouro', 'Rua das Acácias'),
                    numero=dados.get('numero', '100'),
                    bairro=dados.get('bairro', 'Pinheiro'),
                    municipio=dados.get('municipio', 'Maceió'),
                    estado=dados.get('estado', 'AL'),
                    area_risco=area,
                    quantidade_pessoas_residencia=dados.get('quantidade_pessoas_residencia', 1),
                    possui_cadeirante=dados.get('possui_cadeirante', False),
                    quantidade_cadeirantes=dados.get('quantidade_cadeirantes', 0),
                    possui_necessidade_especial=dados.get('possui_necessidade_especial', False)
                )
                HistoricoMorador.objects.create(
                    morador=morador,
                    autor=usuario_criado,
                    campo_alterado='CADASTRO_INICIAL',
                    valor_anterior=None,
                    valor_novo=f"Cadastro realizado na área {area.nome}",
                    justificativa="Auto-cadastro do Morador via aplicativo"
                )

        token_acesso = ServicoTokenJWT.gerar_token(usuario_criado.id, usuario_criado.perfil, segundo_fator_validado=True)

        return Response({
            'mensagem': 'Cadastro realizado com sucesso!',
            'token_acesso': token_acesso,
            'usuario': {
                'id': usuario_criado.id,
                'nome_completo': usuario_criado.nome_completo,
                'cpf': usuario_criado.cpf,
                'email': usuario_criado.email,
                'celular': usuario_criado.celular,
                'perfil': usuario_criado.perfil
            }
        }, status=status.HTTP_201_CREATED)


class VisaoCadastroServidor(APIView):
    """
    Endpoint para cadastro de Servidores Públicos e Agentes de Defesa Civil (Perfil: orgao_responsavel).
    Gera automaticamente o segredo de autenticação de dois fatores (TOTP / 2FA).
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SerializadorCadastroServidor(data=request.data)
        serializer.is_valid(raise_exception=True)
        dados = serializer.validated_data

        cpf = dados['cpf']
        email = dados['email']

        if Usuario.objects.filter(cpf=cpf).exists():
            return Response(
                {'mensagem': f'Já existe um usuário cadastrado com o CPF {cpf}.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if Usuario.objects.filter(email=email).exists():
            return Response(
                {'mensagem': f'Já existe um usuário cadastrado com o e-mail {email}.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        usuario = Usuario(
            nome_completo=dados['nome_completo'],
            cpf=cpf,
            email=email,
            celular=dados['celular'],
            perfil='orgao_responsavel',
            orgao_instituicao=dados['orgao_instituicao'],
            situacao='ativo'
        )
        usuario.definir_senha(dados['senha'])
        segredo_totp = usuario.gerar_segredo_totp()
        usuario.save()

        # Token com segundo fator autenticado para permitir entrada direta pós-cadastro
        token_acesso = ServicoTokenJWT.gerar_token(usuario.id, usuario.perfil, segundo_fator_validado=True)

        return Response({
            'mensagem': 'Servidor público cadastrado com sucesso!',
            'token_acesso': token_acesso,
            'segredo_2fa': segredo_totp,
            'usuario': {
                'id': usuario.id,
                'nome_completo': usuario.nome_completo,
                'cpf': usuario.cpf,
                'email': usuario.email,
                'celular': usuario.celular,
                'perfil': usuario.perfil,
                'orgao_instituicao': usuario.orgao_instituicao,
                'segundo_fator_ativo': True
            }
        }, status=status.HTTP_201_CREATED)

