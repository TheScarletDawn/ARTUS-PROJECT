import streamlit as st
import pandas as pd
import random
import time
import numpy as np
from datetime import datetime
from streamlit_autorefresh import st_autorefresh
import json
import os

columns_html = ""
for col in range(0, 100, 1):
    random_digits = ('01' * 100)[:200]
    duration = 40
    delay = random.uniform(0, 40)
    columns_html += f'<div class="matrix-column" style="left: {col}%; animation-duration: {duration}s; animation-delay: -{delay}s;">{random_digits}</div>'

st.markdown(f"""
<style>
    html, body {{
        margin: 0;
        padding: 0;
        overflow: hidden;
    }}

    .stApp {{
        background: black !important;
        position: fixed;
        width: 100%;
        height: 100%;
    }}

    .matrix-container {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 0;
        display: flex;
    }}

    .matrix-column {{
        flex: 1;
        height: 100%;
        color: #0a0;
        font-family: 'Courier New', monospace;
        font-size: 20px;
        writing-mode: vertical-rl;
        text-orientation: upright;
        white-space: nowrap;
        animation: matrix-flow linear infinite;
        text-shadow: 0 0 5px #0f0;
        opacity: 0.2;
        letter-spacing: 2px;
        line-height: 1.2;
        transform: translateY(-100%);
    }}

    @keyframes matrix-flow {{
        0% {{
            transform: translateY(-100%);
        }}
        100% {{
            transform: translateY(0%);
        }}
    }}

    .main .block-container {{
        position: relative;
        z-index: 1;
        background: transparent;
    }}
</style>

<div class="matrix-container">
    {columns_html}
</div>
""", unsafe_allow_html=True)

st.subheader("Система Визуализации Жизненно Важных Данных")
col1, col2 = st.columns([1, 1])
with col1:
    st.markdown(
    """
    <div style="
        display: flex; 
        flex-direction: column;
        justify-content: center;
        height: 200px;
        line-height: 0;
    ">
        <h2 style="margin: 0; padding: 0; font-size: 48px;">С.В.Ж.В.Д.</h2>
        <h2 style="margin: 0; padding: 0; font-size: 48px;">АРТУС</h2>
        <h2 style="margin: 0; padding: 0; font-size: 48px;">Вектор-9</h2>
    </div>
    """,
    unsafe_allow_html=True
)

with col2:
    st.image("https://i.pinimg.com/originals/d1/e4/21/d1e421f4b4db4f348dba1c56aff8a736.png?nii=t", width=200)

st.subheader("Интерфейс показателей системы.")

st_autorefresh(interval=2000, key="auto")

if 'base_values' not in st.session_state:
    st.session_state.base_values = [100, 2500, 100, 12]
    st.session_state.norma = [100, 2500, 100, 12]
    st.session_state.crash_mode = False
    st.session_state.crash_counter = 0
    st.session_state.crashed = False

st.markdown("""
<style>
    div.stButton > button:first-child {
        border-radius: 10px !important;
        transition: all 0.3s ease !important;
    }
    
    div.stButton > button:first-child:hover {
        transform: scale(1.05) !important;
    }
<style>
""", unsafe_allow_html=True)
if st.button("🔄 Экстренная перезагрузка "):
    st.session_state.base_values = st.session_state.norma.copy()
    st.session_state.crash_mode = False
    st.session_state.crash_counter = 0
    st.session_state.crashed = False

if not st.session_state.crashed:
    if not st.session_state.crash_mode and random.random() < 0.08:
        st.session_state.crash_mode = True
        st.session_state.crash_counter = random.randint(2, 5)
        st.warning("⚠️ Замечена деформация...")

    if st.session_state.crash_mode:
        if st.session_state.crash_counter > 0:
            st.session_state.base_values[0] *= random.uniform(0.8, 0.95)
            st.session_state.base_values[2] -= random.uniform(0, 2)
            st.session_state.base_values[3] *= random.uniform(0.85, 0.97)

            if st.session_state.base_values[2] < 0:
                st.session_state.base_values[2] = 0
            if st.session_state.base_values[3] < 0:
                st.session_state.base_values[3] = 0

            st.session_state.crash_counter -= 1
            st.error(f"⚠️ Опасность! {st.session_state.crash_counter + 1}")
        else:
            st.session_state.crash_mode = False
            st.session_state.crashed = True
            st.error("⚠️ Системой АРТУС замечено критическая дестабилизация. ")
    else:
        st.session_state.base_values[0] += random.uniform(-0, 0)
        st.session_state.base_values[1] += random.uniform(-0, 0)
        st.session_state.base_values[2] += random.choice([-0.3, 0, 0.3])
        st.session_state.base_values[3] += random.uniform(-0.1, 0.1)
else:
    st.error("⚠️ СИСТЕМА ПОВРЕЖДЕНА - ТРЕБУЕТСЯ ВМЕШАТЕЛЬСТВО")

df = pd.DataFrame({
    'Система': ['Модуль рециркуляции кислорода', 'Запасы питьевой воды', 'Заряд аккумуляторных батарей', 'Герметичность модулей'],
    'Работоспособность': [
        f"{int(st.session_state.base_values[0]):,} %",
        f"{int(st.session_state.base_values[1]):,} Литров",
        round(st.session_state.base_values[2], 1),
        f"{st.session_state.base_values[3]:.1f} Баллов"
    ]
})

st.dataframe(df, use_container_width=True)
st.caption(f"Обновлено: {datetime.now().strftime('%H:%M:%S')}")


if 'inventory' not in st.session_state:
    st.session_state.inventory = {
        "Картриджи очистки воздуха": {
            "количество": 12,
            "мин_норма": 5,
            "критично": 2,
            "ед_изм": "шт",
            "иконка": "🔄"
        },
        "Запасные части (общее)": {
            "количество": 47,
            "мин_норма": 20,
            "критично": 10,
            "ед_изм": "шт",
            "иконка": "🔧"
        },
        "Упаковки с питанием": {
            "количество": 86,
            "мин_норма": 30,
            "критично": 15,
            "ед_изм": "уп",
            "иконка": "🍱"
        },
        "Батарейные элементы": {
            "количество": 24,
            "мин_норма": 10,
            "критично": 4,
            "ед_изм": "шт",
            "иконка": "🔋"
        },
        "Медицинские наборы": {
            "количество": 8,
            "мин_норма": 5,
            "критично": 2,
            "ед_изм": "компл",
            "иконка": "💊"
        }
    }

if 'logs' not in st.session_state:
    st.session_state.logs = []

st.markdown("""
<style>
    .inv-row {
        padding: 10px;
        margin: 2px 0;
        border-radius: 5px;
        transition: all 0.2s ease;
        cursor: pointer;
        border-left: 3px solid transparent;
    }
    .inv-row:hover {
        background-color: rgba(0, 255, 0, 0.2) !important;
        border-left: 3px solid #0f0;
        transform: translateX(5px);
    }
    .info-card {
        background-color: rgba(0, 20, 0, 0.7);
        border: 1px solid #0f0;
        border-radius: 10px;
        padding: 20px;
        color: #0f0;
        font-family: 'Courier New', monospace;
    }
    .good {
        color: #0f0;
    }
    .warning {
        color: #ff0;
    }
    .critical {
        color: #f00;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.subheader("📦 ИНВЕНТАРИЗАЦИЯ КРИТИЧЕСКИХ РЕСУРСОВ")

col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown("### Предметы")

    for item_name in st.session_state.inventory.keys():
        item = st.session_state.inventory[item_name]
        status = "🟢" if item["количество"] > item["мин_норма"] else "🟡" if item["количество"] > item[
            "критично"] else "🔴"
        btn_text = f"{item['иконка']} {item_name} {status} {item['количество']} {item['ед_изм']}"

        if st.button(btn_text, key=f"btn_{item_name}", use_container_width=True):
            st.session_state.selected_item = item_name

with col2:
    st.markdown("### Управление")

    if "selected_item" not in st.session_state:
        st.session_state.selected_item = "Картриджи очистки воздуха"

    selected = st.session_state.selected_item
    data = st.session_state.inventory[selected]

    if data["количество"] > data["мин_норма"]:
        status_color = "good"
        status_text = "НОРМА"
    elif data["количество"] > data["критично"]:
        status_color = "warning"
        status_text = "НИЖЕ НОРМЫ"
    else:
        status_color = "critical"
        status_text = "КРИТИЧНО"

    info_html = f"""
    <div class="info-card">
        <div style="display: flex; align-items: center; gap: 20px;">
            <div style="font-size: 60px;">{data['иконка']}</div>
            <div>
                <h2 style="color: #0f0; margin: 0;">{selected}</h2>
                <p class="{status_color}">Статус: {status_text}</p>
            </div>
        </div>
        <hr style="border-color: #0f0; opacity: 0.3;">
        <table style="width: 100%; color: #0f0;">
            <tr>
                <td style="opacity: 0.7;">📊 В наличии:</td>
                <td><b class="{status_color}">{data['количество']} {data['ед_изм']}</b></td>

</tr>
            <tr>
                <td style="opacity: 0.7;">📉 Минимальная норма:</td>
                <td><b>{data['мин_норма']} {data['ед_изм']}</b></td>
            </tr>
            <tr>
                <td style="opacity: 0.7;">⚠️ Критический уровень:</td>
                <td><b>{data['критично']} {data['ед_изм']}</b></td>
            </tr>
        </table>
    """

    st.markdown(info_html, unsafe_allow_html=True)

    st.markdown("#### Изменить количество")

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        if st.button("➖", use_container_width=True):
            if st.session_state.inventory[selected]["количество"] > 0:
                st.session_state.inventory[selected]["количество"] -= 1
                st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] -1 {selected}")

    with col_b:
        if st.button("➕", use_container_width=True):
            st.session_state.inventory[selected]["количество"] += 1
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] +1 {selected}")

    with col_c:
        new_value = st.number_input("Установить", min_value=0, value=data["количество"], step=1,
                                    label_visibility="collapsed")
        if new_value != data["количество"]:
            st.session_state.inventory[selected]["количество"] = new_value
            st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] {selected} = {new_value}")

    st.markdown("</div>", unsafe_allow_html=True)

    with st.expander("📋 Журнал операций"):
        for log in st.session_state.logs[-10:]:
            st.text(log)

    total_items = sum([item["количество"] for item in st.session_state.inventory.values()])
    critical_count = sum([1 for item in st.session_state.inventory.values() if item["количество"] <= item["критично"]])

    st.caption(f"📦 Всего предметов: {total_items} | ⚠️ Критических позиций: {critical_count}")

JOURNAL_FILE = "journal_entries.json"


def load_journal():
    if os.path.exists(JOURNAL_FILE):
        with open(JOURNAL_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_journal(journal):
    with open(JOURNAL_FILE, 'w', encoding='utf-8') as f:
        json.dump(journal, f, ensure_ascii=False, indent=2)


if 'journal' not in st.session_state:
    st.session_state.journal = load_journal()

st.markdown("""
<style>
    .journal-entry {
        padding: 10px;
        margin: 5px 0;
        border-radius: 5px;
        border-left: 3px solid;
        font-family: 'Courier New', monospace;
    }
    .incident {
        background-color: rgba(255, 0, 0, 0.1);
        border-left-color: #ff0000;
    }
    .experiment {
        background-color: rgba(0, 255, 0, 0.1);
        border-left-color: #00ff00;
    }
    .repair {
        background-color: rgba(255, 255, 0, 0.1);
        border-left-color: #ffff00;
    }
    .info-card {
        background-color: rgba(0, 20, 0, 0.7);
        border: 1px solid #0f0;
        border-radius: 10px;
        padding: 20px;
        color: #0f0;
    }
</style>
""", unsafe_allow_html=True)

st.subheader("📋 ЖУРНАЛ СОБЫТИЙ СТАНЦИИ")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### ✍️ Новая запись")

    with st.form("new_entry"):
        event_type = st.selectbox(
            "Тип события",
            ["🔴 Инцидент", "🟢 Эксперимент", "🟡 Ремонт"]
        )

        author = st.text_input("Автор записи", value="Иванов Иван")

        description = st.text_area("Описание", height=100)

        location = st.text_input("Место/сектор")

        submitted = st.form_submit_button("➕ Добавить запись")

        if submitted and description:
            entry = {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "type": event_type,
                "author": author,
                "description": description,
                "location": location
            }
            st.session_state.journal.insert(0, entry)
            save_journal(st.session_state.journal)
            st.success("Запись добавлена!")
            st.rerun()

with col2:
    st.markdown("### 📜 Последние записи")

    if not st.session_state.journal:
        st.info("Журнал пуст. Добавьте первую запись.")

    filter_type = st.selectbox(
        "Фильтр по типу",
        ["Все", "🔴 Инцидент", "🟢 Эксперимент", "🟡 Ремонт"]
    )

    for entry in st.session_state.journal:
        if filter_type != "Все" and entry["type"] != filter_type:
            continue

        css_class = "incident" if "Инцидент" in entry["type"] else "experiment" if "Эксперимент" in entry[
            "type"] else "repair"

        entry_html = f"""
        <div class="journal-entry {css_class}">
            <div style="display: flex; justify-content: space-between;">
                <span><b>{entry['type']}</b></span>
                <span style="opacity: 0.7;">{entry['time']}</span>
            </div>
            <div style="margin-top: 5px;">{entry['description']}</div>
            <div style="margin-top: 5px; opacity: 0.7;">
                👤 {entry['author']} | 📍 {entry['location']}
            </div>
        </div>
        """

        st.markdown(entry_html, unsafe_allow_html=True)

    if st.button("🗑️ Очистить журнал"):
        st.session_state.journal = []
        save_journal(st.session_state.journal)
        st.rerun()

    st.caption(f"📊 Всего записей: {len(st.session_state.journal)}")