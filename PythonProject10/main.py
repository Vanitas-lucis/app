import tkinter as tk
from lists import *
from queue_and_srack import *


app_window = tk.Tk()
app_window.title("Wizualizacja struktur danych – Tkinter")
app_window.geometry("920x620")
app_window.minsize(780, 560)

structures = {
    "Lista jednokierunkowa": SinglyLinkedList(),
    "Lista dwukierunkowa": DoublyLinkedList(),
    "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList(),
    "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList(),
    "Kolejka FIFO": QueueFIFO(),
    "Stos LIFO": StackLIFO(),
}

highlighted_value = None

selected_structure_var = tk.StringVar(value="Lista jednokierunkowa")
head_info_var = tk.StringVar(value="Początek (head): Brak")
tail_info_var = tk.StringVar(value="Koniec (tail): Brak")
size_info_var = tk.StringVar(value="Liczba elementów: 0")
status_info_var = tk.StringVar(value="Wynik ostatniej operacji: Gotowy do pracy")


def get_current_structure():
    return structures[selected_structure_var.get()]


def get_underlying_list():
    struct = get_current_structure()
    if isinstance(struct, QueueFIFO):
        return struct.queue
    if isinstance(struct, StackLIFO):
        return struct.stack
    return struct


def set_status(message: str, is_error: bool = False):
    status_info_var.set(f"Wynik ostatniej operacji: {message}")
    status_label.config(fg="#c62828" if is_error else "#1b5e20")


def parse_integer_input():
    raw_text = value_entry.get().strip()
    if not raw_text:
        set_status("Błąd: Pole wartości jest puste. Wpisz liczbę całkowitą!", is_error=True)
        return None
    try:
        return int(raw_text)
    except ValueError:
        set_status(
            f"Błąd: '{raw_text}' nie jest liczbą całkowitą! Wpisz poprawną liczbę (np. 10, -5).",
            is_error=True,
        )
        return None


def draw_structure(underlying_list):
    canvas.delete("all")

    elements = underlying_list.to_list()
    n = len(elements)

    if n == 0:
        canvas.configure(scrollregion=(0, 0, 760, 280))
        canvas.create_text(
            380, 140,
            text="Struktura jest pusta – dodaj element, aby zobaczyć wizualizację.",
            font=("Segoe UI", 11, "italic"),
            fill="#666666",
        )
        return

    is_doubly = isinstance(underlying_list, DoublyLinkedList)
    is_circular = isinstance(
        underlying_list, (CircularSinglyLinkedList, CircularDoublyLinkedList)
    )

    node_w = 72
    node_h = 44
    gap = 58
    start_x = 85
    y_center = 155
    y_top = y_center - node_h // 2
    y_bottom = y_center + node_h // 2

    node_coords = []

    for idx, value in enumerate(elements):
        x1 = start_x + idx * (node_w + gap)
        x2 = x1 + node_w
        x_mid = (x1 + x2) / 2
        node_coords.append((x1, x2, x_mid))

        is_highlighted = highlighted_value == None and value == highlighted_value
        fill_color = "#fff59d" if is_highlighted else "#e3f2fd"
        outline_color = "#f57f17" if is_highlighted else "#1565c0"

        canvas.create_rectangle(
            x1, y_top, x2, y_bottom,
            fill=fill_color, outline=outline_color, width=2
        )

        canvas.create_text(
            x_mid, y_center,
            text=str(value), font=("Segoe UI", 11, "bold"), fill="#0d47a1"
        )

        if n == 1:
            canvas.create_text(
                x_mid, y_top - 16, text="HEAD / TAIL",
                font=("Segoe UI", 8, "bold"), fill="#2e7d32"
            )
        elif idx == 0:
            canvas.create_text(
                x_mid, y_top - 16, text="HEAD",
                font=("Segoe UI", 8, "bold"), fill="#2e7d32"
            )
        elif idx == n - 1:
            canvas.create_text(
                x_mid, y_top - 16, text="TAIL",
                font=("Segoe UI", 8, "bold"), fill="#c62828"
            )

    for idx in range(n - 1):
        _, x2_curr, _ = node_coords[idx]
        x1_next, _, _ = node_coords[idx + 1]

        if is_doubly:
            canvas.create_line(
                x2_curr, y_center - 8, x1_next, y_center - 8,
                arrow=tk.LAST, width=2, fill="#1565c0"
            )
            canvas.create_line(
                x1_next, y_center + 8, x2_curr, y_center + 8,
                arrow=tk.LAST, width=2, fill="#6a1b9a"
            )
        else:
            canvas.create_line(
                x2_curr, y_center, x1_next, y_center,
                arrow=tk.LAST, width=2, fill="#1565c0"
            )

    first_x1, first_x2, first_mid = node_coords[0]
    last_x1, last_x2, last_mid = node_coords[-1]

    if is_circular:
        if n == 1:
            canvas.create_line(
                last_x2 - 14, y_bottom,
                last_x2 - 14, y_bottom + 42,
                first_x1 + 14, y_bottom + 42,
                first_x1 + 14, y_bottom,
                arrow=tk.LAST, width=2, fill="#d84315", dash=(4, 2)
            )
            canvas.create_text(
                first_mid, y_bottom + 54,
                text="powrót do początku",
                font=("Segoe UI", 8, "bold"), fill="#d84315"
            )
        else:
            canvas.create_line(
                last_mid, y_bottom,
                last_mid, y_bottom + 45,
                first_mid, y_bottom + 45,
                first_mid, y_bottom,
                arrow=tk.LAST, width=2, fill="#d84315", dash=(4, 2)
            )
            canvas.create_text(
                (first_mid + last_mid) / 2, y_bottom + 58,
                text="powrót do początku",
                font=("Segoe UI", 8, "bold"), fill="#d84315"
            )

        if is_doubly:
            if n == 1:
                canvas.create_line(
                    first_x1 + 14, y_top,
                    first_x1 + 14, y_top - 52,
                    last_x2 - 14, y_top - 52,
                    last_x2 - 14, y_top,
                    arrow=tk.LAST, width=2, fill="#6a1b9a", dash=(4, 2)
                )
                canvas.create_text(
                    first_mid, y_top - 64,
                    text="powrót wstecz",
                    font=("Segoe UI", 8, "bold"), fill="#6a1b9a"
                )
            else:
                canvas.create_line(
                    first_mid, y_top,
                    first_mid, y_top - 55,
                    last_mid, y_top - 55,
                    last_mid, y_top,
                    arrow=tk.LAST, width=2, fill="#6a1b9a", dash=(4, 2)
                )
                canvas.create_text(
                    (first_mid + last_mid) / 2, y_top - 67,
                    text="powrót wstecz",
                    font=("Segoe UI", 8, "bold"), fill="#6a1b9a"
                )
    else:
        canvas.create_line(
            last_x2, y_center, last_x2 + 34, y_center,
            arrow=tk.LAST, width=2, fill="#757575"
        )
        canvas.create_text(
            last_x2 + 54, y_center, text="None",
            font=("Segoe UI", 9, "italic"), fill="#757575"
        )

        if is_doubly:
            canvas.create_line(
                first_x1, y_center, first_x1 - 34, y_center,
                arrow=tk.LAST, width=2, fill="#757575"
            )
            canvas.create_text(
                first_x1 - 54, y_center, text="None",
                font=("Segoe UI", 9, "italic"), fill="#757575"
            )

    total_width = max(760, last_x2 + 100)
    canvas.configure(scrollregion=(0, 0, total_width, 280))


def refresh_view():
    underlying = get_underlying_list()
    struct_name = selected_structure_var.get()

    head_val = underlying.head.value if underlying.head is not None else "Brak"
    tail_val = underlying.tail.value if underlying.tail is not None else "Brak"
    count = underlying.count_elements()

    if struct_name == "Stos LIFO":
        head_info_var.set(f"Szczyt stosu (head): {head_val}")
        tail_info_var.set(f"Dno stosu (tail): {tail_val}")
    elif struct_name == "Kolejka FIFO":
        head_info_var.set(f"Przód kolejki (head): {head_val}")
        tail_info_var.set(f"Tył kolejki (tail): {tail_val}")
    else:
        head_info_var.set(f"Początek (head): {head_val}")
        tail_info_var.set(f"Koniec (tail): {tail_val}")

    size_info_var.set(f"Liczba elementów: {count}")
    draw_structure(underlying)


def on_structure_change(_selected_value=None):
    global highlighted_value
    highlighted_value = None

    list_btns_frame.pack_forget()
    fifo_btns_frame.pack_forget()
    lifo_btns_frame.pack_forget()

    name = selected_structure_var.get()
    if name == "Kolejka FIFO":
        fifo_btns_frame.pack(fill="x")
    elif name == "Stos LIFO":
        lifo_btns_frame.pack(fill="x")
    else:
        list_btns_frame.pack(fill="x")

    set_status(f"Wybrano strukturę: {name}.")
    refresh_view()


def handle_add_beginning():
    global highlighted_value
    val = parse_integer_input()
    if val is None:
        return
    highlighted_value = None
    get_current_structure().add_at_beginning(val)
    value_entry.delete(0, tk.END)
    set_status(f"Dodano wartość {val} na początek listy.")
    refresh_view()


def handle_add_end():
    global highlighted_value
    val = parse_integer_input()
    if val is None:
        return
    highlighted_value = None
    get_current_structure().add_at_end(val)
    value_entry.delete(0, tk.END)
    set_status(f"Dodano wartość {val} na koniec listy.")
    refresh_view()


def handle_remove_beginning():
    global highlighted_value
    highlighted_value = None
    removed = get_current_structure().remove_from_beginning()
    if removed is None:
        set_status("Lista jest pusta – brak elementu do usunięcia z początku.", is_error=True)
    else:
        set_status(f"Usunięto z początku wartość: {removed}.")
    refresh_view()


def handle_remove_end():
    global highlighted_value
    highlighted_value = None
    removed = get_current_structure().remove_from_end()
    if removed is None:
        set_status("Lista jest pusta – brak elementu do usunięcia z końca.", is_error=True)
    else:
        set_status(f"Usunięto z końca wartość: {removed}.")
    refresh_view()


def handle_remove_value():
    global highlighted_value
    val = parse_integer_input()
    if val is None:
        return
    highlighted_value = None
    removed = get_current_structure().remove_value(val)
    if removed is None:
        set_status(f"Nie znaleziono wartości {val} do usunięcia.", is_error=True)
    else:
        value_entry.delete(0, tk.END)
        set_status(f"Usunięto z listy wartość: {removed}.")
    refresh_view()


def handle_find():
    global highlighted_value
    val = parse_integer_input()
    if val is None:
        return
    found_node = get_current_structure().find(val)
    if found_node is None:
        highlighted_value = None
        set_status(f"Wartość {val} nie występuje w liście.", is_error=True)
    else:
        highlighted_value = found_node.value
        set_status(f"Znaleziono węzeł o wartości: {found_node.value} (podświetlono na żółto).")
    refresh_view()


def handle_enqueue():
    global highlighted_value
    val = parse_integer_input()
    if val is None:
        return
    highlighted_value = None
    get_current_structure().enqueue(val)
    value_entry.delete(0, tk.END)
    set_status(f"Enqueue: dodano {val} na koniec kolejki.")
    refresh_view()


def handle_dequeue():
    global highlighted_value
    highlighted_value = None
    removed = get_current_structure().dequeue()
    if removed is None:
        set_status("Dequeue: kolejka jest pusta (zwrócono None).", is_error=True)
    else:
        set_status(f"Dequeue: pobrano i usunięto z początku kolejki wartość {removed}.")
    refresh_view()


def handle_peek():
    global highlighted_value
    front_val = get_current_structure().peek()
    if front_val is None:
        highlighted_value = None
        set_status("Peek: kolejka jest pusta (zwrócono None).", is_error=True)
    else:
        highlighted_value = front_val
        set_status(f"Peek: pierwszy element w kolejce to {front_val}.")
    refresh_view()


def handle_push():
    global highlighted_value
    val = parse_integer_input()
    if val is None:
        return
    highlighted_value = None
    get_current_structure().push(val)
    value_entry.delete(0, tk.END)
    set_status(f"Push: położono {val} na szczyt stosu.")
    refresh_view()


def handle_pop():
    global highlighted_value
    highlighted_value = None
    removed = get_current_structure().pop()
    if removed is None:
        set_status("Pop: stos jest pusty (zwrócono None).", is_error=True)
    else:
        set_status(f"Pop: zdjęto ze szczytu stosu wartość {removed}.")
    refresh_view()


top_frame = tk.LabelFrame(
    app_window,
    text="1. Wybór struktury i dane wejściowe",
    padx=10,
    pady=8,
    font=("Segoe UI", 10, "bold"),
)
top_frame.pack(fill="x", padx=12, pady=(10, 5))

tk.Label(top_frame, text="Struktura danych:", font=("Segoe UI", 10)).pack(side="left", padx=(0, 6))

structure_menu = tk.OptionMenu(
    top_frame,
    selected_structure_var,
    *structures.keys(),
    command=on_structure_change,
)
structure_menu.config(width=28, font=("Segoe UI", 10), anchor="w")
structure_menu.pack(side="left", padx=(0, 20))

tk.Label(top_frame, text="Wartość (liczba całkowita):", font=("Segoe UI", 10)).pack(side="left", padx=(0, 6))

value_entry = tk.Entry(top_frame, width=16, font=("Segoe UI", 10))
value_entry.pack(side="left", padx=(0, 10))

ops_frame = tk.LabelFrame(
    app_window,
    text="2. Operacje na wybranej strukturze",
    padx=10,
    pady=8,
    font=("Segoe UI", 10, "bold"),
)
ops_frame.pack(fill="x", padx=12, pady=5)

list_btns_frame = tk.Frame(ops_frame)
fifo_btns_frame = tk.Frame(ops_frame)
lifo_btns_frame = tk.Frame(ops_frame)

tk.Button(list_btns_frame, text="Dodaj na początek", width=16, command=handle_add_beginning).pack(side="left", padx=4, pady=2)
tk.Button(list_btns_frame, text="Dodaj na koniec", width=16, command=handle_add_end).pack(side="left", padx=4, pady=2)
tk.Button(list_btns_frame, text="Usuń z początku", width=16, command=handle_remove_beginning).pack(side="left", padx=4, pady=2)
tk.Button(list_btns_frame, text="Usuń z końca", width=15, command=handle_remove_end).pack(side="left", padx=4, pady=2)
tk.Button(list_btns_frame, text="Usuń wartość", width=14, command=handle_remove_value).pack(side="left", padx=4, pady=2)
tk.Button(list_btns_frame, text="Szukaj", width=12, command=handle_find).pack(side="left", padx=4, pady=2)

tk.Button(fifo_btns_frame, text="Enqueue (dodaj na koniec)", width=24, command=handle_enqueue).pack(side="left", padx=5, pady=2)
tk.Button(fifo_btns_frame, text="Dequeue (usuń z początku)", width=24, command=handle_dequeue).pack(side="left", padx=5, pady=2)
tk.Button(fifo_btns_frame, text="Peek (podgląd początku)", width=24, command=handle_peek).pack(side="left", padx=5, pady=2)

tk.Button(lifo_btns_frame, text="Push (połóż na szczyt)", width=24, command=handle_push).pack(side="left", padx=5, pady=2)
tk.Button(lifo_btns_frame, text="Pop (zdejmij ze szczytu)", width=24, command=handle_pop).pack(side="left", padx=5, pady=2)

info_frame = tk.LabelFrame(
    app_window,
    text="3. Informacje o stanie struktury i wynik operacji",
    padx=10,
    pady=8,
    font=("Segoe UI", 10, "bold"),
)
info_frame.pack(fill="x", padx=12, pady=5)

stats_row = tk.Frame(info_frame)
stats_row.pack(fill="x", pady=(0, 6))

tk.Label(stats_row, textvariable=head_info_var, font=("Segoe UI", 10, "bold"), fg="#1f4e79").pack(side="left", padx=(0, 25))
tk.Label(stats_row, textvariable=tail_info_var, font=("Segoe UI", 10, "bold"), fg="#1f4e79").pack(side="left", padx=(0, 25))
tk.Label(stats_row, textvariable=size_info_var, font=("Segoe UI", 10, "bold"), fg="#1f4e79").pack(side="left")

status_label = tk.Label(
    info_frame,
    textvariable=status_info_var,
    font=("Segoe UI", 10, "bold"),
    fg="#1b5e20",
    anchor="w",
)
status_label.pack(fill="x")

canvas_frame = tk.LabelFrame(
    app_window,
    text="4. Wizualizacja graficzna węzłów i połączeń",
    padx=10,
    pady=8,
    font=("Segoe UI", 10, "bold"),
)
canvas_frame.pack(fill="both", expand=True, padx=12, pady=(5, 12))

canvas = tk.Canvas(
    canvas_frame,
    bg="#ffffff",
    height=290,
    highlightthickness=1,
    highlightbackground="#cccccc",
)
canvas.pack(side="top", fill="both", expand=True)

h_scroll = tk.Scrollbar(canvas_frame, orient="horizontal", command=canvas.xview)
h_scroll.pack(side="bottom", fill="x")
canvas.configure(xscrollcommand=h_scroll.set)

on_structure_change()
app_window.mainloop()