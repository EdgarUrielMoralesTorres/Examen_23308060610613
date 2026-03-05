import flet as ft

def main(page: ft.Page):
    page.title = "Examen Final - Registro de Participantes"
    titulo=ft.Text("Test")
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    nom=ft.TextField(
        label="Nombre Completo del Participante",
        value="")
    
    corr=ft.TextField(
        label="Ingresar Correo del Participante",
        value="")
    
    tall=ft.Dropdown(
        value="Python para Principiantes",
        options=[
        ft.DropdownOption(key="Python para Principiantes", text="Python para Principiantes"),
        ft.DropdownOption(key="Flet Intermedio", text="Flet Intermedio"),
        ft.DropdownOption(key="Análisis de Datos con Pandas", text="Análisis de Datos con Pandas")
        ],
    ) 
    
    ve=ft.Checkbox(label="Requiere computadora portátil", value=False)
    
    Exp=ft.Slider(label="Nivel Experiencia", value=1, min=1 ,max=5, divisions=5)
    
    page.add(
        titulo,
        nom,
        corr,
        tall,
        ve,
        Exp,
          
        
    )

ft.run(main)


