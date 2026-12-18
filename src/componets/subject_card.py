import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#fff; border-left: 6px solid #5865F2; padding:25px; border-radius: 20px; border: 1px solid #d9def0; margin-bottom:20px; color:#172033;">
        <h3 style="margin:0; color: #1e293b; font-size: 1.5rem ">{name}</h3>
        <p style="color:#64748b; margin:10px 0;">Code : <span style="background:#E0E3FF; color:#5865F2; padding:2px 8px; border-radius:5px;">{code} </span> | Section : {section}</p>
        
        """
    
    if stats:
        html+= """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for stat in stats:
            # Accept both (label, value) and legacy (icon, label, value) data.
            # Icons are intentionally omitted from the rendered card.
            if len(stat) == 2:
                label, value = stat
            else:
                _, label, value = stat
            html+= f'<div style="background:#eef0ff; color:#34406b; padding:5px 12px; border-radius:12px; font-size:0.9rem"><b style="color:#414fc4">{value}</b> {label}</div>'
        
        html+= "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
