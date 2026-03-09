import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.gridspec as gridspec
import tkinter as tk
from tkinter import ttk, messagebox
import os

def load_data():
    
    csv_path = "data/data.csv" 
    
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        
        df.columns = df.columns.str.strip()
        for col in df.columns:
            df[col] = df[col].astype(str).str.strip()
        df = df[df['Room'].str.upper() != 'ROOM']
        df['Room'] = df['Room'].str.split('+').str[0].str.strip()

        for col in ["Price", "Room", "Area", "Age", "Floor"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")
        
        df = df.dropna(subset=["Price", "Room", "Area", "Age", "Floor"])
        df = df.reset_index(drop=True)
        
        for col in ["Room", "Area", "Age", "Floor"]:
            df[col] = df[col].astype(int)
        df["Price"] = df["Price"].astype(float)
        
    else:
        np.random.seed(42)
        n = 300
        ilceler = ["Adalar", "Beşiktaş", "Kadıköy", "Üsküdar", "Şişli",
                "Beyoğlu", "Bakırköy", "Maltepe", "Pendik", "Ataşehir"]
        df = pd.DataFrame({
            "Price":    np.random.choice([1_700_000, 2_300_000, 3_100_000, 4_500_000], n),
            "Room":     np.random.choice([1, 2, 3, 4, 5], n),
            "Area":     np.random.randint(50, 250, n),
            "Age":      np.random.randint(0, 35, n),
            "Location": np.random.choice(ilceler, n),
            "Floor":    np.random.randint(0, 20, n),
        })
    return df

BG       = "#0f172a"
CARD     = "#1e293b"
CARD2    = "#162032"
ACCENT   = "#38bdf8"
ACCENT2  = "#818cf8"
TEXT     = "#f1f5f9"
SUBTEXT  = "#94a3b8"
GREEN    = "#4ade80"
BTN_BG   = "#0284c7"
BTN_HOV  = "#0ea5e9"
ENTRY_BG = "#334155"
BORDER   = "#334155"
PALETTE  = ["#38bdf8","#818cf8","#4ade80","#fb923c","#f472b6",
            "#facc15","#34d399","#a78bfa","#60a5fa","#f87171"]

class EvAramaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🏠  İstanbul Satılık Ev Bulucu")
        self.geometry("1200x780")
        self.minsize(900, 600)
        self.configure(bg=BG)
        self.df = load_data()
        self._build_ui()

    def _build_ui(self):
        hdr = tk.Frame(self, bg=BG)
        hdr.pack(fill="x", padx=28, pady=(18, 4))
        tk.Label(hdr, text="🏠  İstanbul Satılık Ev Bulucu",
                font=("Segoe UI", 20, "bold"), bg=BG, fg=ACCENT).pack(side="left")
        tk.Label(hdr, text=f"Toplam {len(self.df)} ilan  •  FATİH SELİM BAYTAR",
                font=("Segoe UI", 9), bg=BG, fg=SUBTEXT).pack(side="right", pady=6)

        fcard = tk.Frame(self, bg=CARD, bd=0)
        fcard.pack(fill="x", padx=28, pady=6)
        self._build_filters(fcard)

        br = tk.Frame(self, bg=BG)
        br.pack(pady=8)
        self._btn(br, "🔍  Ara",     self._search,     BTN_BG,    BTN_HOV  ).pack(side="left", padx=5)
        self._btn(br, "↩  Sıfırla", self._reset,      "#475569", "#64748b" ).pack(side="left", padx=5)
        self._btn(br, "📊  Grafik",  self._show_chart, "#7c3aed", "#9333ea" ).pack(side="left", padx=5)

        self.result_lbl = tk.Label(self, text="", font=("Segoe UI", 9, "italic"),
                                bg=BG, fg=GREEN)
        self.result_lbl.pack()

        tf = tk.Frame(self, bg=BG)
        tf.pack(fill="both", expand=True, padx=28, pady=(0, 18))
        self._build_table(tf)
        self._populate(self.df)

    def _build_filters(self, p):
        self.filters = {}

        # Satır 1 — Fiyat & Alan
        row1 = tk.Frame(p, bg=CARD)
        row1.pack(fill="x", padx=14, pady=(10, 4))
        for lbl in ["Min Fiyat (₺)", "Max Fiyat (₺)", "Min Alan (m²)", "Max Alan (m²)"]:
            self._fe(row1, lbl)

        # Satır 2 — Oda, İlçe, Yaş, Kat
        row2 = tk.Frame(p, bg=CARD)
        row2.pack(fill="x", padx=14, pady=(4, 10))
        self._fc(row2, "Oda Sayısı", ["Hepsi","1","2","3","4","5+"])
        self._fc(row2, "İlçe", ["Hepsi"] + sorted(self.df["Location"].unique().tolist()), w=14)
        self._fe(row2, "Max Bina Yaşı")
        self._fe(row2, "Min Kat")
        self._fe(row2, "Max Kat")

    def _fe(self, parent, label):
        f = tk.Frame(parent, bg=CARD); f.pack(side="left", padx=8)
        tk.Label(f, text=label, bg=CARD, fg=SUBTEXT, font=("Segoe UI", 8)).pack(anchor="w")
        var = tk.StringVar()
        tk.Entry(f, textvariable=var, width=12, bg=ENTRY_BG, fg=TEXT,
                insertbackground=TEXT, relief="flat", font=("Segoe UI", 10)).pack(ipady=5)
        self.filters[label] = var

    def _fc(self, parent, label, values, w=11):
        f = tk.Frame(parent, bg=CARD); f.pack(side="left", padx=8)
        tk.Label(f, text=label, bg=CARD, fg=SUBTEXT, font=("Segoe UI", 8)).pack(anchor="w")
        var = tk.StringVar(value="Hepsi")
        ttk.Combobox(f, textvariable=var, values=values, state="readonly",
                    width=w, font=("Segoe UI", 10)).pack(ipady=3)
        self.filters[label] = var

    def _build_table(self, parent):
        cols = ("Fiyat (₺)", "Oda", "Alan (m²)", "Bina Yaşı", "İlçe", "Kat", "m²/₺")
        st = ttk.Style(); st.theme_use("clam")
        st.configure("D.Treeview", background=CARD, foreground=TEXT,
                    fieldbackground=CARD, rowheight=30, font=("Segoe UI", 10))
        st.configure("D.Treeview.Heading", background=CARD2, foreground=ACCENT,
                    font=("Segoe UI", 10, "bold"), relief="flat")
        st.map("D.Treeview", background=[("selected", ACCENT2)],
            foreground=[("selected", "#fff")])

        self.tree = ttk.Treeview(parent, columns=cols, show="headings", style="D.Treeview")
        for col, w in zip(cols, [155, 65, 90, 90, 120, 55, 130]):
            self.tree.heading(col, text=col, command=lambda c=col: self._sort(c))
            self.tree.column(col, width=w, anchor="center")

        vsb = ttk.Scrollbar(parent, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        self.tree.bind("<Double-1>", self._detail_window)
        self.tree.tag_configure("odd",  background=CARD)
        self.tree.tag_configure("even", background=CARD2)

    def _search(self):
        df = self.df.copy()
        try:
            def gi(k):
                v = self.filters[k].get().strip()
                return int(v) if v else None
            for k, col, op in [("Min Fiyat (₺)","Price",">="),("Max Fiyat (₺)","Price","<="),
                                ("Min Alan (m²)","Area",">="),("Max Alan (m²)","Area","<="),
                                ("Max Bina Yaşı","Age","<="),("Min Kat","Floor",">="),
                                ("Max Kat","Floor","<=")]:
                v = gi(k)
                if v is not None:
                    df = df.query(f"{col} {op} {v}")
            oda = self.filters["Oda Sayısı"].get()
            if oda != "Hepsi":
                df = df[df["Room"] >= 5] if oda == "5+" else df[df["Room"] == int(oda)]
            ilce = self.filters["İlçe"].get()
            if ilce != "Hepsi":
                df = df[df["Location"] == ilce]
        except ValueError:
            messagebox.showerror("Hata", "Sayısal alanlara sadece rkaam girin.")
            return
        self._populate(df)

    def _reset(self):
        for k, var in self.filters.items():
            var.set("Hepsi" if k in ("Oda Sayısı", "İlçe") else "")
        self._populate(self.df)

    def _populate(self, df):
        self.current_df = df.reset_index(drop=True)
        for r in self.tree.get_children(): self.tree.delete(r)
        for i, row in self.current_df.iterrows():
            tag = "odd" if i % 2 == 0 else "even"
            self.tree.insert("", "end", iid=str(i), tags=(tag,),
                            values=(f"{row['Price']:,.0f} ₺",
                                    f"{row['Room']}+1",
                                    f"{row['Area']} m²",
                                    f"{row['Age']} yıl",
                                    row['Location'],
                                    row['Floor'],
                                    f"{row['Price']/row['Area']:,.0f} ₺"))
        self.result_lbl.config(text=f"✅  {len(df)} ilan bulundu")

    def _sort(self, col):
        col_map = {"Fiyat (₺)":"Price","Oda":"Room","Alan (m²)":"Area",
                    "Bina Yaşı":"Age","İlçe":"Location","Kat":"Floor"}
        real = col_map.get(col, col)
        if not hasattr(self, "_lsort"): self._lsort = None
        asc = self._lsort != real
        self.current_df = self.current_df.sort_values(real, ascending=asc)
        self._lsort = real if asc else None
        self._populate(self.current_df)

    def _detail_window(self, event):
        sel = self.tree.selection()
        if not sel: return
        row = self.current_df.iloc[int(sel[0])]
        win = tk.Toplevel(self); win.title("📋  İlan Detayı")
        win.geometry("460x400"); win.configure(bg=BG); win.resizable(False, False)
        tk.Label(win, text="📋  İlan Detayı", font=("Segoe UI", 15, "bold"),
                bg=BG, fg=ACCENT).pack(pady=(18, 6))
        card = tk.Frame(win, bg=CARD, padx=22, pady=18)
        card.pack(fill="both", expand=True, padx=22, pady=8)
        for i, (lbl, val) in enumerate([
            ("💰  Fiyat",     f"{row['Price']:,.0f} ₺"),
            ("🛏  Oda",       f"{row['Room']}+1"),
            ("📐  Alan",      f"{row['Area']} m²"),
            ("🏗  Bina Yaşı", f"{row['Age']} yıl"),
            ("📍  İlçe",      row['Location']),
            ("🏢  Kat",       str(row['Floor'])),
            ("💡  m² Fiyatı", f"{row['Price']/row['Area']:,.0f} ₺/m²"),
        ]):
            tk.Label(card, text=lbl, font=("Segoe UI", 10), bg=CARD,
                    fg=SUBTEXT, anchor="w").grid(row=i, column=0, sticky="w", pady=4, padx=(0,20))
            tk.Label(card, text=val, font=("Segoe UI", 10, "bold"), bg=CARD,
                    fg=TEXT, anchor="w").grid(row=i, column=1, sticky="w", pady=4)
        self._btn(win, "Kapat", win.destroy, BTN_BG, BTN_HOV).pack(pady=10)

    def _show_chart(self):
        df = getattr(self, "current_df", self.df)
        if df.empty:
            messagebox.showinfo("Bilgi", "Gösterilecek veri yok."); return

        win = tk.Toplevel(self)
        win.title("📊  İstatistik Grafikleri")
        win.geometry("1120x700")
        win.configure(bg=BG)

        fig = plt.figure(figsize=(15.5, 8.5), facecolor=BG)
        gs  = gridspec.GridSpec(2, 3, figure=fig,
                                hspace=0.58, wspace=0.38,
                                left=0.07, right=0.97,
                                top=0.91, bottom=0.10)

        def sax(ax, title):
            ax.set_facecolor(CARD)
            ax.set_title(title, color=TEXT, fontsize=10, fontweight="bold", pad=9)
            ax.tick_params(colors=SUBTEXT, labelsize=8)
            for sp in ax.spines.values(): sp.set_color(BORDER)
            ax.yaxis.label.set_color(SUBTEXT)
            ax.xaxis.label.set_color(SUBTEXT)
            ax.grid(color=BORDER, linestyle="--", linewidth=0.4, alpha=0.6, zorder=0)

        # 1 ─ Fiyat histogram 
        ax1 = fig.add_subplot(gs[0, 0])
        prices = df["Price"] / 1_000_000
        n_bins = min(20, max(5, len(df)//10))
        cnts, bins, patches = ax1.hist(prices, bins=n_bins, edgecolor=BG, linewidth=0.5, zorder=3)
        cmap = plt.cm.get_cmap("Blues")
        for patch, val in zip(patches, cnts):
            patch.set_facecolor(cmap(0.35 + 0.55 * val / (max(cnts) or 1)))
        ax1.set_xlabel("Fiyat (Milyon ₺)"); ax1.set_ylabel("İlan Sayısı")
        sax(ax1, "💰 Fiyat Dağılımı")

        # 2 ─ İlçe ortalama fiyat 
        ax2 = fig.add_subplot(gs[0, 1])
        avg = df.groupby("Location")["Price"].mean().sort_values() / 1_000_000
        clrs = [PALETTE[i % len(PALETTE)] for i in range(len(avg))]
        bars = ax2.barh(avg.index, avg.values, color=clrs, edgecolor=BG,
                        linewidth=0.4, height=0.65, zorder=3)
        for bar, val in zip(bars, avg.values):
            ax2.text(val + 0.05, bar.get_y() + bar.get_height()/2,
                    f"{val:.1f}M", va="center", color=TEXT, fontsize=7)
        ax2.set_xlabel("Ort. Fiyat (M₺)")
        sax(ax2, "📍 İlçe Bazlı Ort. Fiyat")

        # 3 ─ Oda sayısı donut
        ax3 = fig.add_subplot(gs[0, 2])
        ax3.set_facecolor(BG)
        cnt_r = df["Room"].value_counts().sort_index()
        wedges, texts, autotexts = ax3.pie(
            cnt_r.values,
            labels=[f"{r}+1" for r in cnt_r.index],
            autopct="%1.0f%%",
            colors=PALETTE[:len(cnt_r)],
            pctdistance=0.78,
            wedgeprops=dict(width=0.52, edgecolor=BG, linewidth=2),
            startangle=90
        )
        for t in texts:   t.set_color(SUBTEXT); t.set_fontsize(8)
        for at in autotexts: at.set_color(TEXT); at.set_fontsize(8); at.set_fontweight("bold")
        ax3.set_title("🛏 Oda Dağılımı", color=TEXT, fontsize=10, fontweight="bold", pad=8)

        # 4 ─ Alan vs Fiyat scatter
        ax4 = fig.add_subplot(gs[1, 0])
        for i, ilce in enumerate(sorted(df["Location"].unique())):
            sub = df[df["Location"] == ilce]
            ax4.scatter(sub["Area"], sub["Price"]/1_000_000,
                        color=PALETTE[i % len(PALETTE)],
                        alpha=0.75, s=22, label=ilce, zorder=3)
        ax4.set_xlabel("Alan (m²)"); ax4.set_ylabel("Fiyat (M₺)")
        sax(ax4, "📐 Alan vs Fiyat")
        ax4.legend(fontsize=6, labelcolor=TEXT, facecolor=CARD,
                    edgecolor=BORDER, ncol=2, framealpha=0.8)

        # 5 ─ Bina yaşı histogram
        ax5 = fig.add_subplot(gs[1, 1])
        ax5.hist(df["Age"], bins=15, color="#fb923c", edgecolor=BG,
                linewidth=0.5, zorder=3)
        ax5.axvline(df["Age"].mean(), color="#facc15", linewidth=1.8,
                    linestyle="--", zorder=4, label=f"Ort: {df['Age'].mean():.1f} yıl")
        ax5.set_xlabel("Bina Yaşı (yıl)"); ax5.set_ylabel("İlan Sayısı")
        sax(ax5, "🏗 Bina Yaşı Dağılımı")
        ax5.legend(fontsize=8, labelcolor=TEXT, facecolor=CARD, edgecolor=BORDER)

        # 6── İlçe ilan sayısı bar
        ax6 = fig.add_subplot(gs[1, 2])
        cnt_l = df["Location"].value_counts()
        clrs6 = [PALETTE[i % len(PALETTE)] for i in range(len(cnt_l))]
        b6 = ax6.bar(cnt_l.index, cnt_l.values, color=clrs6,
                    edgecolor=BG, linewidth=0.4, zorder=3)
        for bar in b6:
            ax6.text(bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 0.3, str(int(bar.get_height())),
                    ha="center", color=TEXT, fontsize=7)
        ax6.set_ylabel("İlan Sayısı")
        plt.setp(ax6.get_xticklabels(), rotation=35, ha="right", fontsize=7)
        sax(ax6, "📊 İlçe Bazlı İlan Sayısı")

        fig.suptitle(f"İstanbul Satılık Ev İstatistikleri  ({len(df)} ilan)",
                    color=ACCENT, fontsize=13, fontweight="bold", y=0.975)

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=8)

    def _btn(self, parent, text, cmd, bg, hover):
        b = tk.Button(parent, text=text, command=cmd, bg=bg, fg="white",
                    relief="flat", font=("Segoe UI", 10, "bold"),
                    padx=18, pady=7, cursor="hand2",
                    activebackground=hover, activeforeground="white")
        b.bind("<Enter>", lambda e: b.config(bg=hover))
        b.bind("<Leave>", lambda e: b.config(bg=bg))
        return b

if __name__ == "__main__":
    app = EvAramaApp()
    app.mainloop()