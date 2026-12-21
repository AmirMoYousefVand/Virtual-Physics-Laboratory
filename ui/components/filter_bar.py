"""
Filter & Search Bar Component.
Provides real-time search across titles, descriptions, and tags,
with interactive category filter pills and live simulator counter.
"""

from typing import Callable, List, Dict
import customtkinter as ctk

from config.settings import (
    BG_HEADER, BG_INPUT, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_MUTED,
    ACCENT_BLUE, BORDER_COLOR, ACCENT_CYAN
)
from utils.font_manager import FontManager
from core.localization import Localization
from ui.lab_style import ACCENT, HOVER, SURFACE, family

class FilterBar(ctk.CTkFrame):
    def __init__(
        self,
        master,
        categories: List[Dict[str, str]],
        on_filter_changed: Callable[[str, str], None],
        **kwargs
    ):
        super().__init__(
            master,
            fg_color=BG_HEADER,
            corner_radius=0,
            border_width=0,
            **kwargs
        )
        self.categories = categories
        self.on_filter_changed = on_filter_changed
        self.current_category = "all"
        self.category_buttons: Dict[str, ctk.CTkButton] = {}

        self._build_ui()
        self.update_texts()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=0)  # Search input
        self.grid_columnconfigure(1, weight=1)  # Category pills
        self.grid_columnconfigure(2, weight=0)  # Count pill

        # 1. Search Box
        search_frame = self.search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.grid(row=0, column=0, padx=(20, 10), pady=8, sticky="w")

        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", self._on_search_input)

        self.search_entry = ctk.CTkEntry(
            search_frame,
            textvariable=self.search_var,
            placeholder_text=Localization.tr("search_placeholder"),
            font=FontManager.get_persian_font(size=11),
            width=260,
            height=34,
            corner_radius=8,
            fg_color=BG_INPUT,
            border_color=BORDER_COLOR,
            border_width=1,
            text_color=TEXT_PRIMARY
        )
        self.search_caption = ctk.CTkLabel(search_frame, text="", text_color=TEXT_SECONDARY)
        self.search_caption.pack(side="left", padx=8)
        self.search_entry.pack(side="left")
        self.search_entry.bind("<FocusIn>", lambda _: self.search_entry.configure(border_color=ACCENT))
        self.search_entry.bind("<FocusOut>", lambda _: self.search_entry.configure(border_color=BORDER_COLOR))

        # 2. Category Pills
        pills_frame = self.pills_frame = ctk.CTkFrame(self, fg_color="transparent")
        pills_frame.grid(row=1, column=0, columnspan=3, padx=12, pady=(1, 8), sticky="w")

        lang = Localization.get_language()
        for cat in self.categories:
            cid = cat["id"]
            name = cat.get(f"name_{lang}", cat.get("name_fa", cid))

            is_active = (cid == self.current_category)
            btn = ctk.CTkButton(
                pills_frame,
                text=name,
                font=FontManager.get_persian_font(size=11, weight="bold" if is_active else "normal"),
                fg_color=ACCENT_BLUE if is_active else SURFACE,
                hover_color="#0284c7" if is_active else HOVER,
                border_width=0 if is_active else 1,
                border_color=BORDER_COLOR,
                text_color=TEXT_PRIMARY if is_active else TEXT_SECONDARY,
                corner_radius=16,
                height=28,
                command=lambda c=cid: self._select_category(c)
            )
            btn.pack(side="left", padx=3)
            self.category_buttons[cid] = btn

        # 3. Count indicator pill
        self.count_badge = ctk.CTkLabel(
            self,
            text=Localization.tr("total_simulators", count=0),
            font=FontManager.get_persian_font(size=11, weight="bold"),
            text_color=ACCENT_CYAN,
            fg_color="#132338",
            corner_radius=14,
            height=28,
            padx=10
        )
        self.count_badge.grid(row=0, column=2, padx=(6, 20), pady=8, sticky="e")

        # Bottom Border
        sep = ctk.CTkFrame(self, fg_color=BORDER_COLOR, height=1, corner_radius=0)
        sep.grid(row=2, column=0, columnspan=3, sticky="ew")

    def _select_category(self, cat_id: str):
        self.current_category = cat_id
        for cid, btn in self.category_buttons.items():
            is_active = (cid == cat_id)
            btn.configure(
                fg_color=ACCENT_BLUE if is_active else SURFACE,
                hover_color="#0284c7" if is_active else HOVER,
                border_width=0 if is_active else 1,
                text_color=TEXT_PRIMARY if is_active else TEXT_SECONDARY,
                font=(family(Localization.get_language() == "fa"), 11, "bold" if is_active else "normal")
            )
        self.on_filter_changed(self.current_category, self.search_var.get())

    def _on_search_input(self, *args):
        self.on_filter_changed(self.current_category, self.search_var.get())

    def update_count(self, count: int):
        self.count_badge.configure(text=Localization.tr("total_simulators", count=count))

    def update_texts(self):
        lang = Localization.get_language()
        rtl = lang == "fa"
        self.search_frame.grid_configure(column=2 if rtl else 0, sticky="e" if rtl else "w")
        self.count_badge.grid_configure(column=0 if rtl else 2, sticky="w" if rtl else "e")
        self.pills_frame.grid_configure(sticky="e" if rtl else "w")
        side = "right" if rtl else "left"
        self.search_caption.pack_configure(side=side)
        self.search_caption.configure(text="جست‌وجو" if rtl else "Search", font=(family(rtl), 12, "bold"))
        self.search_entry.pack_configure(side=side)
        self.search_entry.configure(placeholder_text=Localization.tr("search_placeholder"),
                                    justify="right" if rtl else "left", font=(family(rtl), 12))
        self.count_badge.configure(font=(family(rtl), 11, "bold"))
        for cat in self.categories:
            cid = cat["id"]
            if cid in self.category_buttons:
                name = cat.get(f"name_{lang}", cat.get("name_fa", cid))
                button = self.category_buttons[cid]
                button.pack_configure(side="right" if rtl else "left")
                button.configure(text=name, font=(family(rtl), 11, "bold"))
