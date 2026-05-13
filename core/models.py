from django.db import models

class Campanha(models.Model):
    nome = models.CharField(max_length=100)
    produto = models.CharField(max_length=50)
    quantidade_total = models.IntegerField()
    data_inicio = models.DateField()
    data_fim = models.DateField()

    def __str__(self):
        return self.nome
    
class Lote(models.Model):
    campanha = models.ForeignKey(Campanha, on_delete=models.CASCADE)
    nome = models.CharField(max_length=50)
    quantidade = models.IntegerField()
    vendido = models.IntegerField(default=0)
    preco_litro = models.DecimalField(max_digits=6, decimal_places=2)

    STATUS_CHOICES = [
        ('ativo', 'Ativo'),
        ('planejado', 'Planejado'),
        ('encerrado', 'Encerrado'),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def verificar_e_trocar_lote(self):
        if self.vendido >= self.quantidade and self.status == 'ativo':
            self.status = 'encerrado'
            self.save()

            proximo_lote = Lote.objects.filter(
                campanha=self.campanha,
                status='planejado'
            ).order_by('id').first()

            if proximo_lote:
                proximo_lote.status = 'ativo'
                proximo_lote.save()

    def __str__(self):
        return self.nome
    
class Pedido(models.Model):
    nome_cliente = models.CharField(max_length=100)
    email_cliente = models.EmailField()
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE)
    quantidade_litros = models.IntegerField()
    valor_total = models.DecimalField(max_digits=8, decimal_places=2)
    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome_cliente} - {self.quantidade_litros}L"