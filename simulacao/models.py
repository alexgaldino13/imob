from django.db import models
from decimal import Decimal

class Financiamento(models.Model):
    # Campos existentes
    valor_imovel = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Valor Total do Imóvel")
    valor_entrada = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Recursos Próprios (Entrada + FGTS)")
    taxa_juros_anual = models.DecimalField(max_digits=5, decimal_places=3, verbose_name="Taxa de Juros Anual (%)")
    prazo_meses = models.IntegerField(verbose_name="Prazo Total em Meses")
    
    # NOVOS CAMPOS PARA DESPESAS DE TRANSAÇÃO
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
    
    # PROPERTY: Cálculo automático do Principal Financiado
    @property
    def principal_financiado(self):
        """Calcula o Principal Financiado (Base de cálculo do SAC/PRICE)."""
        # 1. Calcula o principal base (Valor Imóvel - Entrada)
        principal_base = self.valor_imovel - self.valor_entrada
        
        # 2. Adiciona as despesas se o usuário optar por incorporá-las
        if self.incorporar_despesas:
            return principal_base + self.valor_despesas
        else:
            return principal_base
    
    def __str__(self):
        return f"Financiamento de R$ {self.valor_imovel:,.2f} - Prazo {self.prazo_meses} meses"
    
    class Meta:
        verbose_name = "Financiamento"
        verbose_name_plural = "Financiamentos"
