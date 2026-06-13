# python main.py

import flet as ft

def main(page: ft.Page) -> None:
    page.title = "기억 리스트 애플리케이션"
    page.bgcolor = "#F7F4EF"

    memory_list = ft.Column(
        controls=[],
        spacing=8,
    )

    memory_input = ft.TextField(
        hint_text="어떤 것을 기억할까요?",
        height=48,
        bgcolor="#FFFFFF",
        border_radius=12,
        border_color="#000000",
        expand=True,
    )

    def delete_memory(item: ft.Container) -> None:
        memory_list.controls.remove(item)
        page.update()

    def edit_memory(text_control: ft.Text, input_control: ft.TextField) -> None:
        if input_control.visible:
            new_text = input_control.value.strip()

            if new_text == "":
                return

            text_control.value = new_text
            text_control.visible = True
            input_control.visible = False
        else:
            input_control.value = text_control.value
            text_control.visible = False
            input_control.visible = True

        page.update()

    def add_memory(e) -> None:
        text = memory_input.value.strip()

        if text == "":
            return

        text_control = ft.Text(
            text,
            size=14,
            color="#2F3437",
            expand=True,
        )

        input_control = ft.TextField(
            value=text,
            height=40,
            bgcolor="#FFFFFF",
            border_radius=8,
            border_color="#D9DED8",
            expand=True,
            visible=False,
        )

        memory_item = ft.Container(
            bgcolor="#FFFFFF",
            border_radius=12,
            padding=8,
        )

        def toggle_memory(e) -> None:
            if e.control.value:
                memory_item.bgcolor = "#E6F4EA"
                text_control.color = "#6B7280"
            else:
                memory_item.bgcolor = "#FFFFFF"
                text_control.color = "#2F3437"

            page.update()

        checkbox = ft.Checkbox(
            on_change=toggle_memory,
        )

        memory_item.content = ft.Row(
            controls=[
                checkbox,
                text_control,
                input_control,
                ft.IconButton(
                    icon=ft.Icons.EDIT,
                    icon_color="#2F3437",
                    on_click=lambda e: edit_memory(text_control, input_control),
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE,
                    icon_color="#C0392B",
                    on_click=lambda e: delete_memory(memory_item),
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        memory_list.controls.append(memory_item)
        memory_input.value = ""
        page.update()

    top_bar = ft.Row(
        controls=[
            ft.Container(
                content=ft.Icon(
                    ft.Icons.PERSON,
                    color="#2F3437",
                    size=26,
                ),
                width=48,
                height=48,
                bgcolor="#FFE1D6",
                border_radius=12,
                alignment=ft.Alignment(0, 0),
            ),
            ft.Container(
                content=ft.Text(
                    "안녕하세요! 사용자님 오늘은 어떤 것을 기억해 볼까요?",
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color="#2F3437",
                ),
                height=48,
                bgcolor="#FFE1D6",
                border_radius=12,
                padding=16,
                alignment=ft.Alignment(0, 0),
                expand=True,
            ),
        ],
        spacing=10,
    )

    add_bar = ft.Row(
        controls=[
            memory_input,
            ft.Container(
                content=ft.IconButton(
                    icon=ft.Icons.ADD,
                    icon_color="#2F3437",
                    bgcolor="#FFFFFF",
                    width=48,
                    height=48,
                    on_click=add_memory,
                ),
                border=ft.Border(
                    left=ft.BorderSide(2, "#000000"),
                    top=ft.BorderSide(2, "#000000"),
                    right=ft.BorderSide(2, "#000000"),
                    bottom=ft.BorderSide(2, "#000000"),
                ),
                ink=True,
                border_radius=24,
            ),
        ],
        spacing=10,
    )

    page.add(top_bar)
    page.add(add_bar)
    page.add(memory_list)


ft.run(main)