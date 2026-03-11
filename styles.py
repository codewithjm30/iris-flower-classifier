def get_theme_colors(is_dark):
    if is_dark:
        return {
            'bg_main': '#0e1a14',
            'bg_card': '#162a1e',
            'text_primary': '#e8f5e9',
            'text_secondary': '#a5d6a7',
            'accent2': '#43a869',
            'header_grad': 'linear-gradient(135deg, #1b4332, #2d6a4f)',
            'btn_grad': 'linear-gradient(135deg, #2d6a4f, #43a869)',
            'btn_hover': 'linear-gradient(135deg, #1b4332, #2d6a4f)',
            'result_bg': 'linear-gradient(135deg, #1b4332, #2d6a4f)',
            'result_border': '#52b788',
            'result_text': '#d8f3dc',
            'shadow': 'rgba(0,0,0,0.4)',
            'input_bg': '#162a1e',
            'placeholder': '#6a9f7a',
        }
    else:
        return {
            'bg_main': '#f8f5f0',
            'bg_card': '#ffffff',
            'text_primary': '#1b4332',
            'text_secondary': '#40916c',
            'accent2': '#52b788',
            'header_grad': 'linear-gradient(135deg, #2d6a4f, #52b788)',
            'btn_grad': 'linear-gradient(135deg, #2d6a4f, #52b788)',
            'btn_hover': 'linear-gradient(135deg, #1b4332, #2d6a4f)',
            'result_bg': 'linear-gradient(135deg, #d8f3dc, #b7e4c7)',
            'result_border': '#2d6a4f',
            'result_text': '#1b4332',
            'shadow': 'rgba(0,0,0,0.08)',
            'input_bg': '#f8f8f8',
            'placeholder': '#a0b8a8',
        }


def get_css(is_dark):
    c = get_theme_colors(is_dark)
    return f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=Inter:wght@300;400;500&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
        background-color: {c['bg_main']} !important;
    }}

    .main, .block-container {{
        background-color: {c['bg_main']} !important;
        padding-top: 4rem;
    }}

    .header-box {{
        background: {c['header_grad']};
        padding: 1.8rem 2rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 1.8rem;
        box-shadow: 0 6px 24px {c['shadow']};
        display: flex;
        flex-direction: column;
        justify-content: center;
        min-height: 110px;
    }}

    .header-box h1 {{
        font-family: 'Playfair Display', serif;
        color: #ffffff;
        font-size: 1.7rem;
        margin: 0;
        letter-spacing: 0.5px;
        white-space: nowrap;
    }}

    .header-box p {{
        color: #d8f3dc;
        font-size: 0.82rem;
        margin-top: 0.5rem;
        opacity: 0.9;
        white-space: nowrap;
    }}

    .input-card, .history-card {{
        background: {c['bg_card']};
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 16px {c['shadow']};
        margin-bottom: 1.5rem;
    }}

    .section-title {{
        font-family: 'Playfair Display', serif;
        color: {c['text_primary']};
        font-size: 1.2rem;
        margin-bottom: 1rem;
        font-weight: 600;
    }}

    .result-box {{
        background: {c['result_bg']};
        border-left: 5px solid {c['result_border']};
        padding: 1.2rem 1.5rem;
        border-radius: 14px;
        font-size: 1.2rem;
        font-weight: 700;
        color: {c['result_text']};
        margin-bottom: 1rem;
        box-shadow: 0 4px 14px {c['shadow']};
    }}

    .stButton > button {{
        background: {c['btn_grad']};
        color: white !important;
        font-size: 1rem;
        font-weight: 600;
        border: none !important;
        padding: 0.7rem 2.5rem;
        border-radius: 30px;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 14px {c['shadow']};
        letter-spacing: 0.5px;
    }}

    .stButton > button:hover {{
        background: {c['btn_hover']} !important;
        box-shadow: 0 6px 20px {c['shadow']};
        transform: translateY(-1px);
    }}

    .stTextInput > div > div > input {{
        background-color: {c['input_bg']} !important;
        color: {c['text_primary']} !important;
        border: 1.5px solid {c['accent2']} !important;
        border-radius: 10px !important;
        padding: 0.5rem 0.8rem !important;
    }}

    .stTextInput > div > div > input::placeholder {{
        color: {c['placeholder']} !important;
    }}

    .stTextInput label {{
        color: {c['text_secondary']} !important;
        font-weight: 500;
    }}

    .toggle-wrap {{
        margin-top: 2.5rem;
    }}

    .toggle-wrap button {{
        background: transparent !important;
        border: 1.5px solid {c['accent2']} !important;
        color: {c['text_primary']} !important;
        border-radius: 20px !important;
        padding: 0.4rem 0.8rem !important;
        font-size: 0.75rem !important;
        width: auto !important;
        box-shadow: none !important;
    }}

    .toggle-wrap button:hover {{
        background: {c['accent2']} !important;
        color: white !important;
    }}

    [data-testid="stAppViewContainer"] {{
        background-color: {c['bg_main']} !important;
    }}

    [data-testid="stHeader"] {{
        background-color: {c['bg_main']} !important;
    }}

    section[data-testid="stSidebar"] {{
        background-color: {c['bg_card']} !important;
    }}

    footer {{visibility: hidden;}}
    </style>
    """
