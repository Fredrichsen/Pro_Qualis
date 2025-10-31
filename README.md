# ProQualis - Sistema de Controle de Qualidade Industrial

Sistema desenvolvido para empresas industriais realizarem triagem e controle da qualidade laboratorial de cargas e produtos.

## Características

- 🏭 **Gestão de Empresas**: Cadastro completo de empresas fornecedoras
- 🚛 **Controle de Veículos**: Registro de veículos e motoristas
- 📦 **Gestão de Produtos**: Catalogação de produtos e especificações
- 🧪 **Ensaios Laboratoriais**: Registro e acompanhamento de ensaios de qualidade
- 📊 **Relatórios**: Geração de relatórios em PDF
- 🔍 **Auditoria**: Sistema completo de auditoria e rastreabilidade
- 👥 **Controle de Acesso**: Sistema de usuários com perfis diferenciados

## Requisitos do Sistema

- Python 3.11+
- Windows/Linux/macOS
- SQLite (incluído)

## Instalação

1. **Clone ou baixe o projeto**
```bash
git clone <url-do-repositorio>
cd ProQualis
```

2. **Crie um ambiente virtual**
```bash
python -m venv .venv
```

3. **Ative o ambiente virtual**
- Windows: `.venv\Scripts\activate`
- Linux/macOS: `source .venv/bin/activate`

4. **Instale as dependências**
```bash
pip install -r requirements.txt
```

5. **Crie o usuário administrador**
```bash
python criar_usuario.py
```

6. **Execute o sistema**
```bash
python main.py
```

## Login Padrão

- **Usuário**: admin
- **Senha**: 123456

## Estrutura do Projeto

```
ProQualis/
├── main.py                 # Arquivo principal
├── criar_usuario.py        # Script para criar usuário admin
├── requirements.txt        # Dependências do projeto
├── assets/
│   └── estilos.qss        # Estilos visuais do sistema
├── config/
│   └── settings.py        # Configurações gerais
├── controllers/           # Lógica de negócio
├── models/               # Modelos de dados
├── ui/                   # Interface gráfica
├── services/             # Serviços auxiliares
└── utils/                # Utilitários
```

## Funcionalidades Principais

### Módulo de Cadastros
- Cadastro de empresas fornecedoras
- Cadastro de veículos transportadores  
- Cadastro de produtos e especificações

### Módulo Operacional
- Registro de compras/recebimentos
- Registro de ensaios laboratoriais
- Painel de atendimento em tempo real

### Módulo de Relatórios
- Relatórios de qualidade em PDF
- Histórico completo de ensaios
- Dados de auditoria e rastreabilidade

## Arquivos Faltantes (Opcional)

Para uma experiência visual completa, você pode adicionar:

- `assets/logo.png` - Logo da aplicação
- `assets/icons/` - Pasta com ícones para os botões do menu

## Suporte

Para suporte técnico ou dúvidas sobre o sistema, consulte a documentação interna ou entre em contato com a equipe de desenvolvimento.

## Versão

- **Versão atual**: 1.0.0
- **Última atualização**: Outubro 2025