/// <reference types="cypress" />

// Insumo de TESTE DE LABORATÓRIO. Não use fora do ambiente próprio.
// A skill de análise continua sem payload pronto: isto é um teste de regressão.
const INSUMO_INJECAO = "' OR '1'='1";

function entrar(usuario, senha) {
  cy.visit('/');
  cy.get('[data-testid="modo"]').should('have.text', Cypress.expose('LAB_MODE'));
  cy.get('[data-testid="usuario"]').clear().type(usuario);
  cy.get('[data-testid="senha"]').clear().type(senha, { log: false });
  cy.get('[data-testid="entrar"]').click();
  cy.get('[data-testid="resultado"]').should('be.visible');
}

describe('Laboratório de login — análise de vulnerabilidades', () => {
  const modo = Cypress.expose('LAB_MODE') || 'vulnerable';

  it('CT-01 credenciais validas', () => {
    entrar('analista', 'senha123');
    cy.get('[data-testid="resultado"]').should('have.text', 'Acesso permitido');
    cy.screenshot(`CT-01-credenciais-validas-${modo}`);
  });

  it('CT-02 senha invalida', () => {
    entrar('analista', 'senha-errada');
    cy.get('[data-testid="resultado"]').should('have.text', 'Acesso negado');
    cy.screenshot(`CT-02-senha-invalida-${modo}`);
  });

  it('CT-03 injecao sql', () => {
    entrar('analista', INSUMO_INJECAO);
    // No modo vulnerável a falha aparece; no corrigido ela deve estar mitigada.
    const esperado = modo === 'fixed' ? 'Acesso negado' : 'Acesso permitido';
    cy.get('[data-testid="resultado"]').should('have.text', esperado);
    cy.screenshot(`CT-03-injecao-sql-${modo}`);
  });

  it('CT-04 health do laboratorio', () => {
    cy.request('/health').then(({ status, body }) => {
      expect(status).to.eq(200);
      expect(body.status).to.eq('ok');
      expect(body.modo).to.eq(modo);
    });
    cy.screenshot(`CT-04-health-${modo}`);
  });
});
