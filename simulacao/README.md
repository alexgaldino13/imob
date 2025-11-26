# ImobCalc - Simulador Financeiro Imobiliário

## 📋 Resumo das Alterações Realizadas

Este repositório contém a implementação de **cálculo de despesas de transação incorporadas ao financiamento imobiliário** conforme solicitado na conversa com o Gemini.

### ✅ O Que Foi Implementado

- **Novos Campos no Modelo**: `valor_despesas` e `incorporar_despesas`
- **Property Inteligente**: Cálculo automático do principal financiado com suporte a despesas
- **Views Atualizadas**: Suporte completo ao cálculo de despesas
- **Guia Completo**: Documentação passo a passo para implementação local

---

## 📁 Arquivos Incluídos

### 1. `models.py`
Define o modelo `Financiamento` com:
- Campo `valor_despesas` (DecimalField)
- Campo `incorporar_despesas` (BooleanField)
- Property `principal_financiado()` que retorna o principal correto

### 2. `views.py`
Contém as views atualizadas:
- `simulacao_sac_view()` - Usa a property para obter o principal correto
- `simulacao_financiamento_view()` - Processa os novos campos do formulário

### 3. `GUIA_ALTERACOES_DESPESAS.md`
Guia completo com:
- Passos para aplicar as alterações localmente
- Comandos Django (migrations)
- Exemplo de template HTML
- Instruções Git para fazer push

---

## 🚀 Quick Start

### 1. Copiar os arquivos
Copie `models.py` e `views.py` para sua pasta `simulacao/` local

### 2. Executar migrations
```bash
python manage.py makemigrations simulacao
python manage.py migrate
```

### 3. Atualizar template (opcional)
Adicione os novos campos de formulário conforme descrito em `GUIA_ALTERACOES_DESPESAS.md`

### 4. Fazer commit
```bash
git add .
git commit -m "feat: Implementa despesas de transacao incorporadas"
git push
```

---

## 📊 Lógica de Cálculo

### Principal Financiado
```
Se incorporar_despesas = True:
  Principal = (Valor Imóvel - Entrada) + Despesas de Transação

Se incorporar_despesas = False:
  Principal = (Valor Imóvel - Entrada)
```

### Exemplo
- Imóvel: R$ 400.000,00
- Entrada (própria + FGTS): R$ 200.000,00
- Despesas: R$ 15.000,00
- **Principal (com despesas)**: R$ 215.000,00
- **Principal (sem despesas)**: R$ 200.000,00

---

## 🎯 Casos de Uso

### Cenário 1: Usuário com Recursos em Espécie
- Incorporar despesas: ❌ NÃO
- Principal = Valor Imóvel - Entrada
- Despesas pagas à parte

### Cenário 2: Usuário sem Recursos em Espécie
- Incorporar despesas: ✅ SIM
- Principal = (Valor Imóvel - Entrada) + Despesas
- Despesas incluídas no saldo devedor

---

## 🔍 Testes Recomendados

1. Acessar `/admin/` e criar um novo Financiamento
2. Preencher os novos campos (`valor_despesas` e `incorporar_despesas`)
3. Salvar e verificar se a property retorna o valor correto
4. Testar a view SAC e verificar se os cálculos estão corretos

---

## 📚 Documentação

Leia o arquivo `GUIA_ALTERACOES_DESPESAS.md` para:
- Detalhes técnicos completos
- Passo a passo de implementação
- Exemplos de código
- Instruções Git

---

## ✨ Status

✅ **Código-Fonte**: Pronto para uso  
✅ **Documentação**: Completa  
✅ **Migrations**: Inclusa  
✅ **Guia de Implementação**: Detalhado  

---

## 📞 Contato / Suporte

Todas as alterações foram baseadas na conversa com o Google Gemini.
Referência: Discussão sobre cálculo de despesas de transação e incorporação no financiamento imobiliário.

---

**Última atualização**: Novembro 2025  
**Versão**: 1.0
