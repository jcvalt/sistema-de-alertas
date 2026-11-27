import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';

@Component({
  selector: 'app-introducao',
  standalone: true,
  imports: [CommonModule, RouterModule],
  template: `
    <div class="stage" style="padding: 24px 16px;">
      <div style="max-width: 960px; width: 100%; margin: 0 auto;">
        
        <div style="text-align: center; margin-bottom: 30px;">
          <span class="tag b" style="font-size: 13px; padding: 6px 16px; margin-bottom: 12px;">
            <i class="fa-solid fa-shield-halved"></i> Defesa Civil de Alagoas & Gestão de Riscos
          </span>
          <h2 style="font-size: 26px; font-weight: 800; justify-content: center; margin-top: 10px;">
            Sistema Integrado de Alerta e Prevenção de Desastres
          </h2>
          <p class="sm" style="font-size: 15px; max-width: 700px; margin: 8px auto 0;">
            Prevenção de acidentes, monitoramento contínuo de encostas e comunicação em tempo real entre moradores e os técnicos da Defesa Civil.
          </p>
        </div>

        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; margin-bottom: 24px;">
          <div class="card">
            <div style="color: var(--dg); font-size: 26px; margin-bottom: 10px;">
              <i class="fa-solid fa-bell"></i>
            </div>
            <h3>Alertas em Tempo Real</h3>
            <p class="sm">Notificações imediatas no celular para evacuação segura ao menor indício de risco crítico.</p>
          </div>

          <div class="card">
            <div style="color: var(--ac); font-size: 26px; margin-bottom: 10px;">
              <i class="fa-solid fa-map-location-dot"></i>
            </div>
            <h3>Telemetria de Encostas</h3>
            <p class="sm">Acompanhamento contínuo dos pluviômetros e estações meteorológicas em Maceió.</p>
          </div>

          <div class="card">
            <div style="color: var(--ok); font-size: 26px; margin-bottom: 10px;">
              <i class="fa-solid fa-wheelchair"></i>
            </div>
            <h3>Resgate Prioritário</h3>
            <p class="sm">Cadastro confidencial (LGPD) de famílias com cadeirantes, idosos e pessoas acamadas.</p>
          </div>

          <div class="card">
            <div style="color: var(--wn); font-size: 26px; margin-bottom: 10px;">
              <i class="fa-solid fa-bullhorn"></i>
            </div>
            <h3>Canal da Comunidade</h3>
            <p class="sm">Envio de fotos e relatos de trincas, água barrenta e solo cedendo para vistoria rápida.</p>
          </div>
        </div>

        <div class="card" style="padding: 24px; text-align: center; background: var(--sf); border: 2px solid var(--ac);">
          <h3 style="justify-content: center; font-size: 18px; margin-bottom: 14px;">
            <i class="fa-solid fa-circle-nodes" style="color: var(--ac);"></i> Escolha seu Perfil de Acesso
          </h3>
          <div style="display: flex; flex-wrap: wrap; gap: 12px; justify-content: center;">
            <a routerLink="/login" class="btn" style="width: auto; text-decoration: none; padding: 12px 22px;">
              <i class="fa-solid fa-arrow-right-to-bracket"></i> Acessar com Login e Senha
            </a>
            <a routerLink="/cadastro" class="btn s" style="text-decoration: none; padding: 12px 20px;">
              <i class="fa-solid fa-user-plus"></i> Novo Cadastro de Cidadão
            </a>
            <a routerLink="/cadastro-servidor" class="btn s" style="text-decoration: none; padding: 12px 20px;">
              <i class="fa-solid fa-user-shield"></i> Novo Cadastro de Servidor
            </a>
          </div>
        </div>

      </div>
    </div>
  `
})
export class ComponenteIntroducao {}
