import flet as ft

def main(page: ft.Page):
    page.title = "Login"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    

    background = ft.Container(
        expand=True,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            colors=[
                ft.Colors.BLUE_100,
                ft.Colors.PURPLE_100,
                ft.Colors.PINK_100
            ]
        )
    )
    

    title = ft.Text(
        "LOGIN",
        size=28,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_900
    )
    

    email_field = ft.TextField(
        label="E-mail",
        value="mcrf1@aluno.ifnmg.edu.br",
        width=300,
        border_color=ft.Colors.BLUE_900,
        focused_border_color=ft.Colors.BLUE_700,
        color=ft.Colors.BLACK,
        cursor_color=ft.Colors.BLUE_900,
        selection_color=ft.Colors.BLUE_100,
        label_style=ft.TextStyle(color=ft.Colors.BLUE_900)
    )
    
 
    password_field = ft.TextField(
        label="Senha",
        value="123456",
        password=True,
        can_reveal_password=True,
        width=300,
        border_color=ft.Colors.BLUE_900,
        focused_border_color=ft.Colors.BLUE_700,
        color=ft.Colors.BLACK,
        cursor_color=ft.Colors.BLUE_900,
        selection_color=ft.Colors.BLUE_100,
        label_style=ft.TextStyle(color=ft.Colors.BLUE_900)
    )
    

    login_button = ft.ElevatedButton(
        text="Fazer Login",
        width=300,
        height=45,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.BLUE_900,
            color=ft.Colors.WHITE
        )
    )
    

    google_button = ft.OutlinedButton(
        content=ft.Row(
            [
                ft.Image(
                    src="https://hackaday.com/wp-content/uploads/2016/08/google-g-logo.png",
                    width=24,
                    height=24,
                ),
                ft.Text("Logar com o Google", weight=ft.FontWeight.BOLD),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        ),
        width=300,
        height=45,
        style=ft.ButtonStyle(
            color=ft.Colors.BLUE_900,
            side=ft.BorderSide(color=ft.Colors.BLUE_900, width=1)
        )
    )
    

    apple_button = ft.OutlinedButton(
        content=ft.Row(
            [
                ft.Image(
                    src="https://upload.wikimedia.org/wikipedia/commons/f/fa/Apple_logo_black.svg",
                    width=24,
                    height=24,
                    color=ft.Colors.BLACK
                ),
                ft.Text("Logar com a Apple", weight=ft.FontWeight.BOLD),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        ),
        width=300,
        height=45,
        style=ft.ButtonStyle(
            color=ft.Colors.BLACK,
            side=ft.BorderSide(color=ft.Colors.BLACK, width=1)
        )
    )

    create_account_text = ft.Text(
        "Crie sua conta com e-mail aqui",
        size=14,
        color=ft.Colors.BLUE_900,
        weight=ft.FontWeight.BOLD
    )
    

    login_form = ft.Container(
        width=400,
        padding=30,
        bgcolor=ft.Colors.WHITE,
        border_radius=10,
        shadow=ft.BoxShadow(blur_radius=15, color=ft.Colors.BLACK26),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                title,
                ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                email_field,
                password_field,
                login_button,
                ft.Text("ou", size=12, color=ft.Colors.GREY_600),
                google_button,
                apple_button,
                ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                create_account_text
            ]
        )
    )
    
 
    main_container = ft.Container(
        expand=True,
        content=ft.Stack(
            [
                background,
                ft.Container(
                    content=login_form,
                    alignment=ft.alignment.center
                )
            ]
        )
    )
    
    page.add(main_container)

if __name__ == "__main__":
    ft.app(target=main)