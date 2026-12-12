import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora de Combustível"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 24
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    titulo = ft.Text("⛽ Viagem & Combustível", size=24, weight=ft.FontWeight.BOLD)

    campo_distancia = ft.TextField(label="Distância da viagem (km)", keyboard_type=ft.KeyboardType.NUMBER)
    campo_consumo = ft.TextField(label="Consumo do carro (km/L)", keyboard_type=ft.KeyboardType.NUMBER)
    campo_preco = ft.TextField(label="Preço do litro (R$)", keyboard_type=ft.KeyboardType.NUMBER)
    campo_limite = ft.TextField(
        label="Considerar viagem cara acima de (R$)",
        value="300",
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    texto_resultado = ft.Text("Preencha os dados acima e toque em Calcular.", size=16)
    cartao_resultado = ft.Container(
        content=texto_resultado,
        padding=16,
        border_radius=12,
        bgcolor=ft.Colors.BLUE_50,
    )

    def calcular(e):
        try:
            distancia = float(campo_distancia.value.replace(",", "."))
            consumo = float(campo_consumo.value.replace(",", "."))
            preco_litro = float(campo_preco.value.replace(",", "."))
            limite = float(campo_limite.value.replace(",", "."))

            if consumo <= 0:
                texto_resultado.value = "O consumo do carro precisa ser maior que zero."
                cartao_resultado.bgcolor = ft.Colors.AMBER_100
                page.update()
                return

            litros = distancia / consumo
            custo_total = litros * preco_litro

            if custo_total > limite:
                texto_resultado.value = f"Viagem cara!\nLitros: {litros:.1f} L\nCusto total: R$ {custo_total:.2f}"
                cartao_resultado.bgcolor = ft.Colors.RED_100
            else:
                texto_resultado.value = f"Viagem econômica!\nLitros: {litros:.1f} L\nCusto total: R$ {custo_total:.2f}"
                cartao_resultado.bgcolor = ft.Colors.GREEN_100

        except ValueError:
            texto_resultado.value = "Preencha todos os campos com números válidos antes de calcular."
            cartao_resultado.bgcolor = ft.Colors.AMBER_100

        page.update()

    botao = ft.Button(
        "Calcular Gasto",
        on_click=calcular,
        height=48,
    )

    page.add(
        titulo,
        campo_distancia,
        campo_consumo,
        campo_preco,
        campo_limite,
        botao,
        cartao_resultado,
    )

ft.run(main)