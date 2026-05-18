# DOMAIN — X Virality Skills

Mapa inicial do domínio inferido durante o bootstrap. Use este arquivo como glossário curto para alinhar nomes de entidades, fluxos e regras observadas no repositório.

## Contexto

- **Domínio inferido:** Developer Tools
- **Objetivo operacional principal:** reduce discovery time and make X Virality Skills easier to operate
- **Entidades mais frequentes:** Task, User, Skill

## Glossário

| Termo | Definição | Onde aparece |
|---|---|---|
| Task | Entidade recorrente usada para organizar parte importante do projeto. | estrutura de arquivos e documentação |
| User | Conceito operacional que aparece no fluxo principal do repositório. | docs e convenções do projeto |
| Skill | Área usada para validar ou governar mudanças. | scripts, testes ou docs |

## Entidades principais

### Task

- O que é: artefato ou conceito central detectado durante a inspeção automática.
- Onde aparece: arquivos com nomes relacionados a task.
- Papel no projeto: ajuda a estruturar o fluxo de Developer Tools.

### User

- O que é: artefato ou conceito central detectado durante a inspeção automática.
- Onde aparece: arquivos com nomes relacionados a user.
- Papel no projeto: ajuda a estruturar o fluxo de Developer Tools.

### Skill

- O que é: artefato ou conceito central detectado durante a inspeção automática.
- Onde aparece: arquivos com nomes relacionados a skill.
- Papel no projeto: ajuda a estruturar o fluxo de Developer Tools.

## Diagrama de entidades

```mermaid
erDiagram
    PROJECT ||--o{ DOCUMENTATION : "describes"
    PROJECT ||--o{ WORKFLOW : "executes"
    WORKFLOW ||--o{ ENTITY : "organizes"

    TASK {
        string name
        string source
    }
    USER {
        string name
        string source
    }
    SKILL {
        string name
        string source
    }
```

## Regras de negócio observadas

- O código deve ser entendido por meio dos manifests, docs e testes antes de qualquer edição ampla.
- Comandos de desenvolvimento e validação precisam existir em documentação operacional.
- Novas mudanças devem preservar o contexto compartilhado do repositório.

## Termos que devem ficar consistentes

| Termo | Uso recomendado |
|---|---|
| product | o repositório ou aplicação principal |
| workflow | sequência operacional para entregar mudança |
| evidence | artefato de validação, como report, trace ou log |

## Fontes consultadas

| Task | Elemento recorrente detectado no código ou na estrutura do projeto. | source tree / docs |
| User | Elemento recorrente detectado no código ou na estrutura do projeto. | source tree / docs |
| Skill | Elemento recorrente detectado no código ou na estrutura do projeto. | source tree / docs |

## Histórico

| Data | Mudança | Quem |
|---|---|---|
| 2026-05-18 | Mapa inicial gerado automaticamente | core-team |
