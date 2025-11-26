# GUIA COMPLETO: Implementação de Despesas de Transação no Simulador ImobCalc

## Ł RESUMO DO QUE FOI ALTERADO

Baseado na conversa com o Gemini, todas as alterações realizadas implementam o cálculo de **despesas de transação incorporadas ao financiamento**. Isso permite que usuários que não tém recursos em espécie possam simular o financiamento incluindo ITBI, cartório, avaliação, etc.

### Principal Financiado Corrigido
**Fórmula:**
- Se incorporar despesas: `Principal = (Valor Imóvel - Entrada) + Despesas de Transação`
- Se NÃO incorporar: `Principal = (Valor Imóvel - Entrada)`

---

## 2. ARQUIVOS CRIADOS NO GITHUB

### a) `simulacao/models.py`
**Alterações principais:**
- Adicionado campo `valor_despesas` (DecimalField) para armazenar o valor das despesas
- Adicionado campo `incorporar_despesas` (BooleanField) para controlar se as despesas serão inclusor no cálculo
- Adicionado @property `principal_financiado()` que calcula automaticamente o principal correto

```python
@property
def principal_financiado(self):
    principal_base = self.valor_imovel - self.valor_entrada
    if self.incorporar_despesas:
        return principal_base + self.valor_despesas
    else:
        return principal_base
```

### b) `simulacao/views.py`
**Alterações principais:**
- Atualizada `simulacao_sac_view()` para usar a property `principal_financiado` do modelo
- Adicionada lógica de cálculo na view principal para processar os novos campos
- O cálculo da tabela SAC agora utiliza o principal financiado correto

---

## 3. PASSOS PARA APLICAR NO SEU PROJETO LOCAL

### Etapa A: Atualizar o `models.py` Local

1. Abra o arquivo `simulacao/models.py` na sua máquina
2. Localize a classe `Financiamento`
3. Adicione os novos campos:

```python
# NOVOS CAMPOS PARA DESPESAS
valor_despesas = models.DecimalField(
    max_digits=12,
    decimal_places=2,
    default=0.00,
    verbose_name="Total de Despesas de Transação (ITBI, Cartório, Avaliação, etc.)"
)

incorporar_despesas = models.BooleanField(
    default=True,
    verbose_name="Incorporar Despesas no Financiamento?"
)

@property
def principal_financiado(self):
    """Calcula o Principal Financiado (Base de cálculo do SAC/PRICE)."""
    principal_base = self.valor_imovel - self.valor_entrada
    if self.incorporar_despesas:
        return principal_base + self.valor_despesas
    else:
        return principal_base
```

### Etapa B: Executar Migrações Django

Abra o terminal na pasta do seu projeto:

```bash
# 1. Criar a migração
python manage.py makemigrations simulacao

# 2. Aplicar a migração
python manage.py migrate
```

### Etapa C: Atualizar `views.py`

1. Abra o arquivo `simulacao/views.py`
2. Localize a função `simulacao_sac_view()`
3. Substitua a linha que obtém o principal:

```python
# ANTES:
principal_para_calculo = primeiro_financiamento.valor_principal

# DEPOIS:
principal_para_calculo = primeiro_financiamento.principal_financiado
```

### Etapa D: Atualizar o Template HTML (Formulário)

Adicione ao seu template HTML dois novos campos logo após o campo de "Entrada":

```html
<div class="form-group">
    <label for="id_valor_despesas">Total de Despesas de Transação (ITBI, Cartório, Avaliação, etc.):</label>
    <input type="number" step="0.01" name="valor_despesas" id="id_valor_despesas" value="{{ request.POST.valor_despesas|default:0.00 }}" class="form-control">
    <small class="form-text text-muted">*Dica: Estime entre 4% e 6% do valor do imóvel para estas despesas.</small>
</div>

<div class="form-check">
    <input type="checkbox" class="form-check-input" name="incorporar_despesas" id="id_incorporar_despesas" {% if request.POST.incorporar_despesas %}checked{% endif %}>
    <label class="form-check-label" for="id_incorporar_despesas">
        Incorporar este valor de Despesas ao Financiamento (aumenta o saldo devedor)?
    </label>
</div>
```

---

## 4. TESTE LOCAL ANTES DE FAZER COMMIT

1. Abra o Django Admin (`/admin/`)
2. Localize o registro de Financiamento
3. Verifique se os novos campos (`valor_despesas` e `incorporar_despesas`) aparecem no formulário
4. Teste preenchendo com valores e salvando
5. Teste a view SAC para garantir que os cálculos estão corretos

---

## 5. GIT COMMANDS PARA ENVIAR PARA GITHUB

Depós fazer todas as alterações locais e testar:

```bash
# 1. Verificar o status das alterações
git status

# 2. Adicionar todos os arquivos modificados
git add .

# 3. Fazer o commit com mensagem descritiva
git commit -m "feat: Implementa despesas de transacao incorporadas no calculo do principal financiado"

# 4. Enviar para o GitHub
git push
```

---

## 6. ESTRUTURA ESPERADA DO CÓDIGO

Após aplicar todas as alterações, seu projeto terá esta estrutura:

```
fi/
└─ simulacao/
   └─ models.py              (COM novos campos e @property)
   └─ views.py              (COM uso de principal_financiado)
   └─ templates/
      └─ tabela_price.html   (COM novos campos de formulário)
```

---

## 7. REFERÉNCIAS DA CONVERSA

Todas as alterações são baseadas na conversa de diagnóstico com o Gemini que identificou:
- ✅ Erro de formato de dados (327.650,72 vs 32765072.00)
- ✅ Necessidade de incorporar despesas no financiamento
- ✅ Implementação de formulário com campos para controlar essa incorporação
- ✅ Limpeza de espaços em branco no HTML (já feita localmente)

**Status Final:** ✅ PRONTO PARA IMPLEMENTAÇÃO
