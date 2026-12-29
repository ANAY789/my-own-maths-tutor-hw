from groq import generate_response
import io,streamlit as st
system_prompt = """ you are math mastermind for every math problem 1)show step by step solution 2)explain reasoning 3)give alternate method if possible 4)verify answer if possible 5)use proper notation 6)break complex problems into parts
format : problem → steps → final answer → concepts used.be precise and educational."""
def math_generate(problem:str,level:str,temperature=0.1,max_tokens=1024) -> str:
    prompt = f"{system_prompt}\n\nMath problem ({level}) : {problem}"
    return generate_response(prompt,temperature=temperature,max_tokens=max_tokens)
def export_txt(history):
    txt = "\n\n".join([f"Q{i}:{h['q']}\nA{i}:{h['a']}" for i,h in enumerate(history,1)])
    return io.BytesIO(txt.encode("utf-8"))
def setup_ui():
    st.set_page_config(page_title="math mastermind",layout="centered")
    st.title("math mastermind")
    st.write("solve any math problem with detailed step by step explanations")
    with st.expander("examples"):
        st.markdown('- Algebra: "Solve 2x² + 5x − 3 = 0"\n'
                    '- Calculus: "Derivative of sin(x²) + ln(x)"\n'
                    '- Geometry: "Area of triangle (0,0),(3,4),(6,0)"\n'
                    '- Probability: "P(sum=7 with two dice)"')
    st.session_state.setdefault("history", [ ])
    st.session_state.setdefault("k",0)       
    c1,c2 = st.columns([1,2])
    if c1.button("clear"):
        st.session_state.history = []; 
        st.rerun()
    if st.session_state.history:
        c2.download_button("export",export_txt(st.session_state.history),"math_mastermind_solutions.txt","text/plain")
    with st.form("math_form",clear_on_sumbit=True):
        q = st.text_area("enter your math problem:",height=100,placeholder="example:solve xsquare + 5x +6=0",key=f"q_{st,session_state.k}")
    a,b = st.columns([3,1])
    solve = a.form_submit_button("solve",use_container_width=True)
    level = b.selectbox("level",["basic","intermediate","advanced"],index=1)
    if solve:
        if not q.strip(): st.warning("enter a problem first")
        else:
            with st.spinnr("solving ..."):
                ans=math_generate(q.strip(),level)
            st.session_state.history.insert(0,{"q":q.strip(),"a":ans,"lvl":level})
            st.session_state.k +=1; st.rerun()
    if not st.session_state.history:
        return
    st.markdown("solution history(latest first)")
    st.markdown("""<style>.box{max-height:500px;overflow-y:auto;border:2px solid #4CAF50;padding:12px;background:#f7fbff;border-radius:10px}
        .q{font-weight:700;color:#2E7D32;margin-top:12px}
        .lvl{display:inline-block;background:#FF9800;color:#fff;padding:2px 8px;border-radius:12px;font-size:12px;margin-left:8px}
        .a{white-space:pre-wrap;color:#1B5E20;background:#fff;padding:10px;border-radius:8px;border-left:4px solid #4CAF50;margin:6px 0 14px}
        </style>""", unsafe_allow_html=True)

    html = '<div class="box">'
    for i, h in enumerate(st.session_state.history, 1):
        html += f'<div class="q">Q{i}: {h["q"]}<span class="lvl">{h["lvl"]}</span></div>'
        html += f'<div class="a">{h["a"]}</div>'
    st.markdown(html + "</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    setup_ui()
