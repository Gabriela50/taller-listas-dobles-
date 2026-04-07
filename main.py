import tkinter as tk
from tkinter import messagebox


class BouquetOrder:
    def __init__(self, order_id, customer_name, flower_type, occasion, main_color, card_message):
        self.order_id = order_id
        self.customer_name = customer_name
        self.flower_type = flower_type
        self.occasion = occasion
        self.main_color = main_color
        self.card_message = card_message
        self.previous_order = None
        self.next_order = None

    def get_display_text(self):
        return (
            f"ID: {self.order_id}\n"
            f"Cliente: {self.customer_name}\n"
            f"Flor: {self.flower_type}\n"
            f"Ocasión: {self.occasion}\n"
            f"Color principal: {self.main_color}\n"
            f"Mensaje: {self.card_message}\n"
            f"{'-' * 40}\n"
        )


class BouquetRibbon:
    def __init__(self, max_size=10):
        self.head_order = None
        self.tail_order = None
        self.current_order = None
        self.size = 0
        self.max_size = max_size

    def is_full(self):
        return self.size >= self.max_size

    def is_empty(self):
        return self.size == 0

    def append_order(self, new_order):
        if self.is_full():
            return False, "No se pueden agregar más pedidos. Se alcanzó la capacidad máxima."

        if self.is_empty():
            self.head_order = new_order
            self.tail_order = new_order
            self.current_order = new_order
        else:
            new_order.previous_order = self.tail_order
            self.tail_order.next_order = new_order
            self.tail_order = new_order

        self.size += 1
        return True, "Pedido agregado correctamente al final."

    def prepend_order(self, new_order):
        if self.is_full():
            return False, "No se pueden agregar más pedidos. Se alcanzó la capacidad máxima."

        if self.is_empty():
            self.head_order = new_order
            self.tail_order = new_order
            self.current_order = new_order
        else:
            new_order.next_order = self.head_order
            self.head_order.previous_order = new_order
            self.head_order = new_order

        self.size += 1
        return True, "Pedido agregado correctamente al inicio."

    def insert_at_position(self, position, new_order):
        if self.is_full():
            return False, "No se pueden agregar más pedidos. Se alcanzó la capacidad máxima."

        if position < 0 or position > self.size:
            return False, "Posición inválida."

        if position == 0:
            return self.prepend_order(new_order)

        if position == self.size:
            return self.append_order(new_order)

        current = self.head_order
        index = 0

        while index < position:
            current = current.next_order
            index += 1

        previous_node = current.previous_order

        previous_node.next_order = new_order
        new_order.previous_order = previous_node
        new_order.next_order = current
        current.previous_order = new_order

        self.size += 1
        return True, f"Pedido insertado en la posición {position}."

    def remove_order_by_id(self, order_id):
        if self.is_empty():
            return False, "No hay pedidos para eliminar."

        current = self.head_order

        while current is not None:
            if current.order_id == order_id:
                if current == self.head_order and current == self.tail_order:
                    self.head_order = None
                    self.tail_order = None
                    self.current_order = None

                elif current == self.head_order:
                    self.head_order = current.next_order
                    self.head_order.previous_order = None
                    if self.current_order == current:
                        self.current_order = self.head_order

                elif current == self.tail_order:
                    self.tail_order = current.previous_order
                    self.tail_order.next_order = None
                    if self.current_order == current:
                        self.current_order = self.tail_order

                else:
                    current.previous_order.next_order = current.next_order
                    current.next_order.previous_order = current.previous_order
                    if self.current_order == current:
                        self.current_order = current.next_order

                self.size -= 1
                return True, f"Pedido con ID {order_id} eliminado correctamente."

            current = current.next_order

        return False, "No se encontró un pedido con ese ID."

    def move_forward(self):
        if self.is_empty():
            return False, "No hay pedidos registrados."

        if self.current_order is None:
            self.current_order = self.head_order
            return True, "Ubicado en el primer pedido."

        if self.current_order.next_order is not None:
            self.current_order = self.current_order.next_order
            return True, "Se avanzó al siguiente pedido."

        return False, "Ya estás en el último pedido."

    def move_backward(self):
        if self.is_empty():
            return False, "No hay pedidos registrados."

        if self.current_order is None:
            self.current_order = self.tail_order
            return True, "Ubicado en el último pedido."

        if self.current_order.previous_order is not None:
            self.current_order = self.current_order.previous_order
            return True, "Se regresó al pedido anterior."

        return False, "Ya estás en el primer pedido."

    def get_current_order(self):
        if self.current_order is None:
            return None
        return self.current_order

    def to_forward_list(self):
        orders = []
        current = self.head_order

        while current is not None:
            orders.append(current)
            current = current.next_order

        return orders

    def to_backward_list(self):
        orders = []
        current = self.tail_order

        while current is not None:
            orders.append(current)
            current = current.previous_order

        return orders

    def search_by_occasion(self, occasion):
        results = []
        current = self.head_order

        while current is not None:
            if current.occasion.lower() == occasion.lower():
                results.append(current)
            current = current.next_order

        return results

    def search_by_color(self, color):
        results = []
        current = self.head_order

        while current is not None:
            if current.main_color.lower() == color.lower():
                results.append(current)
            current = current.next_order

        return results

    def recursive_count(self):
        return self._recursive_count_from(self.head_order)

    def _recursive_count_from(self, current):
        if current is None:
            return 0
        return 1 + self._recursive_count_from(current.next_order)


class BloomRibbonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bloom Ribbon - Gestión de Ramos")
        self.root.geometry("1000x720")
        self.root.config(bg="#FFF7FB")

        self.ribbon = BouquetRibbon(max_size=10)

        self.build_title()
        self.build_form()
        self.build_buttons()
        self.build_search_section()
        self.build_output_area()

    def build_title(self):
        title_label = tk.Label(
            self.root,
            text="Bloom Ribbon - Gestión de Ramos",
            font=("Arial", 20, "bold"),
            bg="#F8C8DC",
            fg="#5C5470",
            pady=10
        )
        title_label.pack(fill="x", pady=10)

    def build_form(self):
        form_frame = tk.Frame(self.root, bg="#FFF7FB")
        form_frame.pack(pady=10)

        labels = [
            "ID del pedido",
            "Nombre del cliente",
            "Tipo de flor",
            "Ocasión",
            "Color principal",
            "Mensaje de tarjeta"
        ]

        self.entries = {}

        for index, label_text in enumerate(labels):
            label = tk.Label(
                form_frame,
                text=label_text,
                font=("Arial", 11, "bold"),
                bg="#FFF7FB",
                fg="#5C5470"
            )
            label.grid(row=index, column=0, padx=10, pady=6, sticky="e")

            entry = tk.Entry(form_frame, width=40, font=("Arial", 11), bg="#FFFFFF", fg="#5C5470")
            entry.grid(row=index, column=1, padx=10, pady=6)

            self.entries[label_text] = entry

        position_label = tk.Label(
            form_frame,
            text="Posición para insertar",
            font=("Arial", 11, "bold"),
            bg="#FFF7FB",
            fg="#5C5470"
        )
        position_label.grid(row=6, column=0, padx=10, pady=6, sticky="e")

        self.position_entry = tk.Entry(form_frame, width=40, font=("Arial", 11), bg="#FFFFFF", fg="#5C5470")
        self.position_entry.grid(row=6, column=1, padx=10, pady=6)

    def build_buttons(self):
        button_frame = tk.Frame(self.root, bg="#FFF7FB")
        button_frame.pack(pady=10)

        buttons = [
            ("Agregar pedido", self.add_order, "#F8C8DC"),
            ("Insertar en posición", self.insert_order, "#E9D5FF"),
            ("Eliminar por ID", self.remove_order, "#FFDCC8"),
            ("Anterior", self.move_backward, "#D8F3DC"),
            ("Siguiente", self.move_forward, "#D8F3DC"),
            ("Mostrar actual", self.show_current_order, "#F8C8DC"),
            ("Mostrar hacia adelante", self.show_forward_orders, "#E9D5FF"),
            ("Mostrar hacia atrás", self.show_backward_orders, "#E9D5FF"),
            ("Contar recursivamente", self.show_recursive_count, "#FFDCC8")
        ]

        row = 0
        column = 0

        for text, command, color in buttons:
            button = tk.Button(
                button_frame,
                text=text,
                command=command,
                width=22,
                font=("Arial", 10, "bold"),
                bg=color,
                fg="#5C5470",
                relief="raised",
                bd=2
            )
            button.grid(row=row, column=column, padx=8, pady=8)

            column += 1
            if column > 2:
                column = 0
                row += 1

    def build_search_section(self):
        search_frame = tk.Frame(self.root, bg="#FFF7FB")
        search_frame.pack(pady=10)

        occasion_label = tk.Label(
            search_frame,
            text="Buscar por ocasión",
            font=("Arial", 11, "bold"),
            bg="#FFF7FB",
            fg="#5C5470"
        )
        occasion_label.grid(row=0, column=0, padx=10, pady=5)

        self.occasion_search_entry = tk.Entry(search_frame, width=22, font=("Arial", 11))
        self.occasion_search_entry.grid(row=0, column=1, padx=10, pady=5)

        occasion_button = tk.Button(
            search_frame,
            text="Buscar ocasión",
            command=self.search_by_occasion,
            bg="#F8C8DC",
            fg="#5C5470",
            font=("Arial", 10, "bold")
        )
        occasion_button.grid(row=0, column=2, padx=10, pady=5)

        color_label = tk.Label(
            search_frame,
            text="Buscar por color",
            font=("Arial", 11, "bold"),
            bg="#FFF7FB",
            fg="#5C5470"
        )
        color_label.grid(row=1, column=0, padx=10, pady=5)

        self.color_search_entry = tk.Entry(search_frame, width=22, font=("Arial", 11))
        self.color_search_entry.grid(row=1, column=1, padx=10, pady=5)

        color_button = tk.Button(
            search_frame,
            text="Buscar color",
            command=self.search_by_color,
            bg="#E9D5FF",
            fg="#5C5470",
            font=("Arial", 10, "bold")
        )
        color_button.grid(row=1, column=2, padx=10, pady=5)

    def build_output_area(self):
        output_frame = tk.Frame(self.root, bg="#FFF7FB")
        output_frame.pack(pady=10, fill="both", expand=True)

        output_label = tk.Label(
            output_frame,
            text="Resultados",
            font=("Arial", 14, "bold"),
            bg="#FFF7FB",
            fg="#5C5470"
        )
        output_label.pack()

        self.output_text = tk.Text(
            output_frame,
            height=16,
            width=100,
            font=("Consolas", 10),
            bg="#FFFFFF",
            fg="#5C5470"
        )
        self.output_text.pack(padx=10, pady=10)

    def get_form_data(self):
        order_id = self.entries["ID del pedido"].get().strip()
        customer_name = self.entries["Nombre del cliente"].get().strip()
        flower_type = self.entries["Tipo de flor"].get().strip()
        occasion = self.entries["Ocasión"].get().strip()
        main_color = self.entries["Color principal"].get().strip()
        card_message = self.entries["Mensaje de tarjeta"].get().strip()

        if not all([order_id, customer_name, flower_type, occasion, main_color, card_message]):
            return None

        return BouquetOrder(order_id, customer_name, flower_type, occasion, main_color, card_message)

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.position_entry.delete(0, tk.END)

    def display_message(self, text):
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, text)

    def display_orders(self, orders, title):
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, f"{title}\n{'=' * 50}\n")
        if not orders:
            self.output_text.insert(tk.END, "No hay pedidos para mostrar.\n")
            return

        for order in orders:
            self.output_text.insert(tk.END, order.get_display_text())

    def add_order(self):
        new_order = self.get_form_data()
        if new_order is None:
            messagebox.showwarning("Datos incompletos", "Por favor completa todos los campos.")
            return

        success, message = self.ribbon.append_order(new_order)
        messagebox.showinfo("Resultado", message)
        if success:
            self.clear_form()
            self.show_forward_orders()

    def insert_order(self):
        new_order = self.get_form_data()
        if new_order is None:
            messagebox.showwarning("Datos incompletos", "Por favor completa todos los campos.")
            return

        position_text = self.position_entry.get().strip()
        if not position_text.isdigit():
            messagebox.showwarning("Posición inválida", "Ingresa una posición numérica válida.")
            return

        position = int(position_text)
        success, message = self.ribbon.insert_at_position(position, new_order)
        messagebox.showinfo("Resultado", message)
        if success:
            self.clear_form()
            self.show_forward_orders()

    def remove_order(self):
        order_id = self.entries["ID del pedido"].get().strip()
        if order_id == "":
            messagebox.showwarning("ID requerido", "Ingresa el ID del pedido a eliminar.")
            return

        success, message = self.ribbon.remove_order_by_id(order_id)
        messagebox.showinfo("Resultado", message)
        self.show_forward_orders()

    def move_forward(self):
        success, message = self.ribbon.move_forward()
        messagebox.showinfo("Navegación", message)
        self.show_current_order()

    def move_backward(self):
        success, message = self.ribbon.move_backward()
        messagebox.showinfo("Navegación", message)
        self.show_current_order()

    def show_current_order(self):
        current_order = self.ribbon.get_current_order()
        if current_order is None:
            self.display_message("No hay un pedido actual.\n")
            return

        self.display_message("Pedido actual\n" + "=" * 50 + "\n" + current_order.get_display_text())

    def show_forward_orders(self):
        orders = self.ribbon.to_forward_list()
        self.display_orders(orders, "Pedidos de inicio a fin")

    def show_backward_orders(self):
        orders = self.ribbon.to_backward_list()
        self.display_orders(orders, "Pedidos de fin a inicio")

    def search_by_occasion(self):
        occasion = self.occasion_search_entry.get().strip()
        if occasion == "":
            messagebox.showwarning("Campo vacío", "Ingresa una ocasión para buscar.")
            return

        results = self.ribbon.search_by_occasion(occasion)
        self.display_orders(results, f"Resultados para la ocasión: {occasion}")

    def search_by_color(self):
        color = self.color_search_entry.get().strip()
        if color == "":
            messagebox.showwarning("Campo vacío", "Ingresa un color para buscar.")
            return

        results = self.ribbon.search_by_color(color)
        self.display_orders(results, f"Resultados para el color: {color}")

    def show_recursive_count(self):
        total = self.ribbon.recursive_count()
        self.display_message(
            "Conteo recursivo\n"
            + "=" * 50
            + f"\nCantidad total de pedidos: {total}\n"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = BloomRibbonApp(root)
    root.mainloop()