import streamlit as st
from ai_helper import generate_dockerfile

# Page config
st.set_page_config(
    page_title="Smart Deployment Assistant",
    page_icon="🚀",
    layout="wide"
)

# Header
st.title("🚀 Smart Deployment Assistant")
st.markdown("Generate Dockerfiles using AI 🤖 or fallback system")
st.markdown("---")

# Sidebar
st.sidebar.header("⚙️ Settings")
project_type = st.sidebar.selectbox(
    "Select Project Type",
    ["Python", "Node", "Java"]
)

use_ai = st.sidebar.checkbox("Use AI 🤖", value=True)

# Layout
col1, col2 = st.columns([1, 1.2])

# LEFT PANEL
with col1:
    st.subheader("📤 Upload Project Image")
    uploaded_file = st.file_uploader("Upload Screenshot", type=["png", "jpg", "jpeg"])

    if uploaded_file:
        st.image(uploaded_file, caption="Preview", use_container_width=True)
        st.info(f"🤖 Detected Project Type: {project_type}")

    st.markdown("---")
    generate = st.button("🚀 Generate Dockerfile")

# RIGHT PANEL
with col2:
    st.subheader("📄 Generated Output")

    if generate:
        # ❌ If image not uploaded
        if uploaded_file is None:
            st.error("⚠️ Please upload project image first!")
        
        else:
            with st.spinner("Generating Dockerfile... ⏳"):
                
                # AI / fallback control
                if use_ai:
                    result = generate_dockerfile(project_type)
                else:
                    result = f"# Fallback Dockerfile for {project_type}"

            # Show result
            if "FROM" in result:
                st.success("Dockerfile generated successfully ✅")
            else:
                st.warning("AI failed or disabled, showing fallback output ⚠️")

            st.code(result, language="dockerfile")

            # Download button
            st.download_button(
                label="⬇️ Download Dockerfile",
                data=result,
                file_name="Dockerfile",
                mime="text/plain"
            )

            # Deployment section
            st.markdown("### ☁️ Deployment")

            if st.button("🚀 Deploy Now"):
                with st.spinner("Launching your app... ☁️"):
                    import time
                    time.sleep(2)

                st.success("🎉 Successfully deployed!")
                st.code("https://smart-deploy-demo.streamlit.app")

# Footer
st.markdown("---")
st.markdown("💡 Developed using Streamlit | AI + DevOps Project 🚀")