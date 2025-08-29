import flet as ft

def main(page: ft.Page):
    page.title = "Todos App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30
    

    tasks = []
    filter_status = "all"
 
    new_task_field = ft.TextField(
        hint_text="Whats needs to be done?", 
        expand=True
    )
    
    tasks_column = ft.Column()
    items_left_text = ft.Text("0 active item(s) left")
    
    # Funções (definidas primeiro)
    def add_task(e=None):
        if new_task_field.value.strip():
            task_text = new_task_field.value
            new_task_field.value = ""
            
            task_checkbox = ft.Checkbox(
                label=task_text, 
                value=False
            )
            
            
            delete_btn = ft.IconButton(
                icon=ft.Icons.DELETE_OUTLINE,
                data=task_checkbox,
                on_click=delete_task
            )
            
            
            task_checkbox.on_change = task_status_changed
            
        
            task_row = ft.Row(
                controls=[task_checkbox, delete_btn],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            )
            
           
            tasks.append({
                "row": task_row,
                "checkbox": task_checkbox,
                "completed": False
            })
            
            tasks_column.controls.append(task_row)
            update_counts()
            apply_filter()  
            page.update()
    
    def delete_task(e):
        task_checkbox = e.control.data
        for task in tasks[:]:
            if task["checkbox"] == task_checkbox:
                tasks_column.controls.remove(task["row"])
                tasks.remove(task)
                break
        update_counts()
        page.update()
    
    def task_status_changed(e):
        checkbox = e.control
        for task in tasks:
            if task["checkbox"] == checkbox:
                task["completed"] = checkbox.value
                break
        update_counts()
        apply_filter()  
    
    def filter_changed(e):
        nonlocal filter_status
        filter_index = filter_tabs.selected_index
        if filter_index == 0:
            filter_status = "all"
        elif filter_index == 1:
            filter_status = "active"
        else:
            filter_status = "completed"
        apply_filter()
    
    def apply_filter():
        for task in tasks:
            if filter_status == "all":
                task["row"].visible = True
            elif filter_status == "active":
                task["row"].visible = not task["completed"]
            else:
                task["row"].visible = task["completed"]
        page.update()
    
    def update_counts():
        active_count = sum(1 for task in tasks if not task["completed"])
        items_left_text.value = f"{active_count} active item(s) left"
    
    def clear_completed(e):
        for task in tasks[:]:
            if task["completed"]:
                tasks_column.controls.remove(task["row"])
                tasks.remove(task)
        update_counts()
        apply_filter()  
        page.update()
    

    filter_tabs = ft.Tabs(
        selected_index=0,
        on_change=filter_changed,
        tabs=[
            ft.Tab(text="all"),
            ft.Tab(text="active"), 
            ft.Tab(text="completed")
        ],
    )
    

    new_task_field.on_submit = add_task
    
 
    page.add(
        ft.Column(
            width=600,
            controls=[
                ft.Row(
                    [ft.Text(value="Todos", style=ft.TextThemeStyle.HEADLINE_MEDIUM)],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Row(
                    controls=[
                        new_task_field,
                        ft.FloatingActionButton(
                            icon=ft.Icons.ADD, 
                            on_click=add_task,
                            mini=True
                        ),
                    ],
                ),
                ft.Column(
                    spacing=25,
                    controls=[
                        filter_tabs,
                        tasks_column,
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                items_left_text,
                                ft.OutlinedButton(
                                    text="Clear completed", 
                                    on_click=clear_completed
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        )
    )
    initial_tasks = [
        "all active completed",
        "Create Flet app", 
        "Final touches",
        "Deploy app"
    ]
    
    for task_text in initial_tasks:
        new_task_field.value = task_text
        add_task()

ft.app(target=main)