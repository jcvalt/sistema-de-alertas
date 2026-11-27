"""
Modelos do Módulo de Cadastro de Moradores (RF001, RF009, RS002, RS005, RNF07, Tópico 1.1 da Ata)
Regras de negócio:
- O cadastro é voltado estritamente às áreas de risco (Tópico 1.1 da Ata).
- O CPF identifica o morador e NÃO pode ser alterado após o cadastro.
- Morador atualiza suas informações quando quiser; mantém HISTÓRICO das alterações.
- Dados de saúde e mobilidade são sensíveis e protegidos por criptografia de campo (RS002).
"""
from django.db import models
from nucleo.criptografia import servico_criptografia


class Morador(models.Model):
    usuario = models.OneToOneField(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        related_name='perfil_morador',
        verbose_name='Usuário Vinculado'
    )
    cpf = models.CharField(
        max_length=14,
        unique=True,
        verbose_name='CPF (Não pode ser alterado)'
    )
    nome_completo = models.CharField(max_length=255, verbose_name='Nome Completo')
    celular = models.CharField(max_length=20, verbose_name='Celular / WhatsApp')

    # Dados de endereço detalhados (RF001)
    cep = models.CharField(max_length=9, verbose_name='CEP')
    logradouro = models.CharField(max_length=255, verbose_name='Logradouro')
    numero = models.CharField(max_length=20, verbose_name='Número')
    bairro = models.CharField(max_length=150, verbose_name='Bairro')
    municipio = models.CharField(max_length=150, verbose_name='Município')
    estado = models.CharField(max_length=2, default='AL', verbose_name='Estado')
    complemento = models.CharField(max_length=150, null=True, blank=True, verbose_name='Complemento')

    # Vínculo obrigatório com área de risco (RF001, Tópico 1.1 da Ata)
    area_risco = models.ForeignKey(
        'areas_risco.AreaRisco',
        on_delete=models.RESTRICT,
        related_name='moradores',
        verbose_name='Área de Risco Vinculada'
    )

    # Informações de composição familiar e socorro
    quantidade_pessoas_residencia = models.PositiveIntegerField(
        default=1,
        verbose_name='Pessoas na Residência'
    )
    relacao_pessoas_residencia = models.TextField(
        null=True,
        blank=True,
        verbose_name='Relação das Pessoas na Residência'
    )

    # Dados sensíveis de mobilidade e saúde (RS002)
    possui_cadeirante = models.BooleanField(
        default=False,
        verbose_name='Existe cadeirante / mobilidade reduzida'
    )
    quantidade_cadeirantes = models.PositiveIntegerField(
        default=0,
        verbose_name='Quantidade de Cadeirantes'
    )
    possui_necessidade_especial = models.BooleanField(
        default=False,
        verbose_name='Alguém doente ou com necessidade especial'
    )
    descricao_necessidade_especial_criptografada = models.TextField(
        null=True,
        blank=True,
        verbose_name='Descrição de Necessidade Especial (Criptografada)'
    )

    data_cadastro = models.DateTimeField(auto_now_add=True, verbose_name='Data do Cadastro')
    data_ultima_atualizacao = models.DateTimeField(auto_now=True, verbose_name='Última Atualização')

    class Meta:
        db_table = 'morador'
        verbose_name = 'Morador'
        verbose_name_plural = 'Moradores'
        ordering = ['nome_completo']

    def __str__(self):
        return f"{self.nome_completo} - {self.cpf} ({self.area_risco.nome})"

    @property
    def endereco_formatado(self) -> str:
        """Formata o endereço para exibição idêntica ao protótipo HTML."""
        comp = f", {self.complemento}" if self.complemento else ""
        return f"{self.logradouro}, {self.numero}{comp} – {self.bairro}, {self.municipio}/{self.estado}"

    @property
    def descricao_necessidade_especial(self) -> str:
        """Propriedade com descriptografia transparente (RS002)."""
        if not self.descricao_necessidade_especial_criptografada:
            return ""
        return servico_criptografia.descriptografar(self.descricao_necessidade_especial_criptografada)

    @descricao_necessidade_especial.setter
    def descricao_necessidade_especial(self, valor: str):
        """Propriedade com criptografia transparente (RS002)."""
        if valor:
            self.descricao_necessidade_especial_criptografada = servico_criptografia.criptografar(valor)
        else:
            self.descricao_necessidade_especial_criptografada = None


class HistoricoMorador(models.Model):
    """
    Entidade de rastreabilidade para auditoria de alterações de cadastro (RF001, RNF07).
    """
    morador = models.ForeignKey(
        Morador,
        on_delete=models.CASCADE,
        related_name='historicos',
        verbose_name='Morador'
    )
    autor = models.ForeignKey(
        'usuarios.Usuario',
        on_delete=models.RESTRICT,
        verbose_name='Autor da Alteração'
    )
    data_hora = models.DateTimeField(auto_now_add=True, verbose_name='Data e Hora da Alteração')
    campo_alterado = models.CharField(max_length=100, verbose_name='Campo Alterado')
    valor_anterior = models.TextField(null=True, blank=True, verbose_name='Valor Anterior')
    valor_novo = models.TextField(null=True, blank=True, verbose_name='Valor Novo')
    justificativa = models.CharField(max_length=255, null=True, blank=True, verbose_name='Justificativa')

    class Meta:
        db_table = 'historico_morador'
        verbose_name = 'Histórico do Morador'
        verbose_name_plural = 'Históricos dos Moradores'
        ordering = ['-data_hora']

    def __str__(self):
        return f"Alteração em {self.morador.nome_completo} ({self.campo_alterado}) por {self.autor.nome_completo}"
