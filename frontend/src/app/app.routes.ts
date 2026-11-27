import { Routes } from '@angular/router';
import { ComponenteIntroducao } from './modulos/introducao/introducao.component';
import { ComponenteLogin } from './modulos/autenticacao/login.component';
import { ComponenteCadastro } from './modulos/autenticacao/cadastro.component';
import { ComponenteCadastroServidor } from './modulos/autenticacao/cadastro_servidor.component';
import { ComponenteSegundoFator } from './modulos/autenticacao/segundo_fator.component';
import { ComponenteMoradorLayout } from './modulos/morador/morador_layout.component';
import { ComponenteInicioMorador } from './modulos/morador/inicio/inicio.component';
import { ComponenteOcorrenciaMorador } from './modulos/morador/ocorrencia/ocorrencia.component';
import { ComponenteAcoesMorador } from './modulos/morador/acoes/acoes.component';
import { ComponentePrevencaoMorador } from './modulos/morador/prevencao/prevencao.component';
import { ComponenteCadastroMorador } from './modulos/morador/cadastro/cadastro.component';

import { ComponentePainelLayout } from './modulos/painel_orgao/painel_layout.component';
import { ComponenteEmitirAlerta } from './modulos/painel_orgao/emitir_alerta/emitir_alerta.component';
import { ComponenteAreasRisco } from './modulos/painel_orgao/areas_risco/areas_risco.component';
import { ComponenteMoradoresConsulta } from './modulos/painel_orgao/moradores/moradores.component';
import { ComponenteOcorrenciasPainel } from './modulos/painel_orgao/ocorrencias/ocorrencias.component';
import { ComponenteSensoresPainel } from './modulos/painel_orgao/sensores/sensores.component';
import { ComponentePublicarAcao } from './modulos/painel_orgao/publicar_acao/publicar_acao.component';
import { ComponentePublicarPrevencao } from './modulos/painel_orgao/publicar_prevencao/publicar_prevencao.component';
import { ComponenteUsuariosPainel } from './modulos/painel_orgao/usuarios/usuarios.component';

import { guardaAutenticacao } from './nucleo/guards/autenticacao.guard';
import { guardaPerfil } from './nucleo/guards/perfil.guard';

export const routes: Routes = [
  { path: '', redirectTo: 'introducao', pathMatch: 'full' },
  { path: 'introducao', component: ComponenteIntroducao },
  { path: 'login', component: ComponenteLogin },
  { path: 'cadastro', component: ComponenteCadastro },
  { path: 'cadastro-servidor', component: ComponenteCadastroServidor },
  { path: 'segundo-fator', component: ComponenteSegundoFator },

  // Rotas do Aplicativo do Morador
  {
    path: 'morador',
    component: ComponenteMoradorLayout,
    canActivate: [guardaAutenticacao],
    children: [
      { path: '', redirectTo: 'inicio', pathMatch: 'full' },
      { path: 'inicio', component: ComponenteInicioMorador },
      { path: 'ocorrencia', component: ComponenteOcorrenciaMorador },
      { path: 'acoes', component: ComponenteAcoesMorador },
      { path: 'prevencao', component: ComponentePrevencaoMorador },
      { path: 'cadastro', component: ComponenteCadastroMorador },
    ]
  },

  // Rotas do Painel de Gestão do Órgão Responsável / Administrador
  {
    path: 'painel',
    component: ComponentePainelLayout,
    canActivate: [guardaAutenticacao, guardaPerfil],
    data: { perfis: ['orgao_responsavel', 'administrador'] },
    children: [
      { path: '', redirectTo: 'alerta', pathMatch: 'full' },
      { path: 'alerta', component: ComponenteEmitirAlerta },
      { path: 'areas', component: ComponenteAreasRisco },
      { path: 'moradores', component: ComponenteMoradoresConsulta },
      { path: 'ocorrencias', component: ComponenteOcorrenciasPainel },
      { path: 'sensores', component: ComponenteSensoresPainel },
      { path: 'publicar-acao', component: ComponentePublicarAcao },
      { path: 'publicar-prevencao', component: ComponentePublicarPrevencao },
      { path: 'usuarios', component: ComponenteUsuariosPainel },
    ]
  },

  { path: '**', redirectTo: 'login' }
];
