from django.shortcuts import render
from decimal import Decimal
from .models import Financiamento
from .calculadora import calcular_sac

def simulacao_sac_view(request):
    """
    View para exibir a tabela de amortização SAC com o cálculo correto
    do principal financiado, considerando as despesas de transação incorporadas.
    """
    try:
        # 1. Tenta pegar o primeiro financiamento do banco de dados
        primeiro_financiamento = Financiamento.objects.first()
        
        if not primeiro_financiamento:
            context = {'erro': 'Nenhum financiamento encontrado no banco de dados. Insira um via /admin/.'}
            return render(request, 'simulacao_sac.html', context)
        
        # 2. NOVO: Obtém o principal financiado corrigido (com a property)
        # Isso considera a lógica: Principal Base + Despesas (se incorporadas)
        principal_para_calculo = primeiro_financiamento.principal_financiado
        
        # 3. Chama a lógica de cálculo SAC com o principal correto
        tabela_amortizacao = calcular_sac(
            principal=principal_para_calculo,
            taxa_juros=primeiro_financiamento.taxa_juros_anual,
            prazo=primeiro_financiamento.prazo_meses
        )
        
        # 4. Calcula os totais (para o rodápé da tabela)
        total_juros = sum(item['juros'] for item in tabela_amortizacao)
        total_seguros = sum(item['seguros_taxas'] for item in tabela_amortizacao)
        total_parcela = sum(item['parcela_total'] for item in tabela_amortizacao)
        
        # 5. Prepara o contexto COMPLETO, incluindo os totais e o principal correto
        context = {
            'financiamento': primeiro_financiamento,
            'tabela': tabela_amortizacao,
            'total_juros': total_juros,
            'total_seguros': total_seguros,
            'total_parcela': total_parcela,
            'principal_financiado_real': principal_para_calculo,  # Passa o valor correto para o template
        }
        
    except Exception as e:
        context = {'erro': f'Ocorreu um erro no cálculo: {e}'}
    
    # 6. Renderiza a página
    return render(request, 'simulacao_sac.html', context)


def simulacao_financiamento_view(request):
    """
    View principal que l ida com o formulário, cálculo e comparação de vários cenários.
    Agora inclui suporte ao cálculo de despesas de transação e sua incorporação no financiamento.
    """
    def to_decimal(value, default=0):
        """Converte string para Decimal."""
        return Decimal(value) if value and value.strip() else Decimal(default)
    
    def to_int(value, default=0):
        """Converte string para int."""
        return int(value) if value and value.strip() else int(default)
    
    if request.method == 'POST':
        try:
            # Coleta dados do formulário
            valor_imovel = to_decimal(request.POST.get('valor_imovel'))
            entrada = to_decimal(request.POST.get('entrada'))
            prazo_anos = to_int(request.POST.get('prazo_anos'))
            taxa_anual = to_decimal(request.POST.get('taxa_anual'))
            
            # NOVO: Coleta dados de despesas
            valor_despesas = to_decimal(request.POST.get('valor_despesas', '0'))
            incorporar_despesas = request.POST.get('incorporar_despesas') == 'on'
            
            # Cálcula o principal financiado
            principal_base = valor_imovel - entrada
            if incorporar_despesas:
                principal_final = principal_base + valor_despesas
            else:
                principal_final = principal_base
            
            # Resto da lógica (ex: cálculos comparativos, etc.)
            # ...
            
            context = {
                'titulo': 'ImobCalc - Simulador Financeiro Completo',
                'principal_base': principal_base,
                'principal_final': principal_final,
                'valor_despesas': valor_despesas,
                'incorporar_despesas': incorporar_despesas,
            }
            
            return render(request, 'simulacao/tabela_price.html', context)
            
        except Exception as e:
            context = {'erro': f'Ocorreu um erro no processamento: {e}'}
            return render(request, 'simulacao/tabela_price.html', context)
    
    # GET request - renderiza formulário inicial
    context = {'titulo': 'ImobCalc - Simulador Financeiro Completo'}
    return render(request, 'simulacao/tabela_price.html', context)
