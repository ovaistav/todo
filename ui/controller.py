import tkinter as tk
from .view import TodoView
from services.interface import ITodoService
from domain import BulkResult

class TodoController:
    def __init__(self, view: TodoView, service: ITodoService):
        self.view = view
        self.service = service

        self._bind_events()
        self.refresh_table()

    def _bind_events(self):
        self.view.add_btn.config(command=self.handle_create)
        self.view.update_btn.config(command=self.handle_update)
        self.view.complete_btn.config(command=self.handle_complete_bulk)
        self.view.delete_btn.config(command=self.handle_delete_bulk)
        self.view.sort_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh_table())
        self.view.tree.bind("<<TreeviewSelect>>", self.handle_selection_change)

    def refresh_table(self):
        for item in self.view.tree.get_children():
            self.view.tree.delete(item)

        sort_param = self.view.sort_var.get()
        try:
            tasks = self.service.get_all(order_by=sort_param)
            for task in tasks:
                status = "Done" if task.is_completed else "Pending"
                self.view.tree.insert("", tk.END, iid=task.id, values=(
                    task.id,
                    task.title,
                    status,
                    task.created.strftime("%Y-%m-%d %H:%M"),
                    task.updated.strftime("%Y-%m-%d %H:%M")
                ))
        except Exception as e:
            self.view.show_error(f"Load Error: {str(e)}")

    def handle_create(self):
        title, desc = self.view.get_form_data()
        if not title:
            self.view.show_error("Title is required")
            return
        try:
            self.service.create(title=title, description=desc or None)
            self.view.clear_form()
            self.refresh_table()
        except Exception as e:
            self.view.show_error(str(e))

    def handle_selection_change(self, event):
        selected = self.view.tree.selection()
        if len(selected) == 1:
            task_id = int(selected[0])
            try:
                task = self.service.get_by_id(task_id)
                self.view.set_form_data(task.title, task.description)
            except Exception:
                pass

    def handle_update(self):
        selected = self.view.tree.selection()
        if not selected:
            self.view.show_error("Please select a single task to update")
            return
        
        task_id = int(selected[0])
        title, desc = self.view.get_form_data()
        try:
            self.service.update(task_id, title=title, description=desc)
            self.refresh_table()
            self.view.show_info("Success", "Task updated successfully")
        except Exception as e:
            self.view.show_error(str(e))

    def handle_complete_bulk(self):
        selected = self.view.tree.selection()
        if not selected:
            return

        ids = [int(tid) for tid in selected]
        result = self.service.complete_many(ids)
        self._display_bulk_result("Bulk Completion", result)
        self.refresh_table()

    def handle_delete_bulk(self):
        selected = self.view.tree.selection()
        if not selected:
            return

        if self.view.ask_confirmation("Confirm Deletion", "Delete selected tasks?"):
            ids = [int(tid) for tid in selected]
            result = self.service.delete_many(ids)
            self._display_bulk_result("Bulk Deletion", result)
            self.refresh_table()

    def _display_bulk_result(self, title, result: BulkResult):
        report = (
            f"Processed: {result.total}\n"
            f"Success: {result.success_count}\n"
            f"Failed: {result.failure_count}\n"
        )
        if result.errors:
            report += "\nError details:\n"
            for item_id, error_msg in result.errors.items():
                report += f"- ID {item_id}: {error_msg}\n"
        
        self.view.show_info(title, report)