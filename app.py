
import streamlit as st
import streamlit.components.v1 as components
from pypdf import PdfReader

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Scorer",
    page_icon="📄",
    layout="wide"
)

# ==========================================
# FUTURISTIC CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(92, 48, 180, 0.22),
            transparent 35%
        ),
        radial-gradient(
            circle at 90% 80%,
            rgba(0, 180, 255, 0.15),
            transparent 35%
        ),
        #080b18;

    color: #ffffff;
}

/* Hide default Streamlit header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #ffffff;
    text-shadow: 0 0 20px rgba(126, 87, 255, 0.7);
    animation: fadeDown 1s ease;
}

.gradient-text {
    background: linear-gradient(
        90deg,
        #9b7bff,
        #23d5ff
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #a6b0d0;
    font-size: 16px;
    margin-bottom: 20px;
}

/* Section headings */
h2, h3 {
    color: #c4b5fd !important;
}

/* Glass cards */
[data-testid="stFileUploader"],
[data-testid="stTextArea"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(145,120,255,0.3);
    border-radius: 16px;
    padding: 12px;
}

/* Text area */
.stTextArea textarea {
    background: rgba(15,20,43,0.95) !important;
    color: #ffffff !important;
    border: 1px solid #51468c !important;
    border-radius: 12px !important;
}

/* File uploader text */
[data-testid="stFileUploader"] label {
    color: #ffffff !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background: linear-gradient(
        100deg,
        #754cff,
        #087ee8
    );

    color: white;
    border: 1px solid #8b7bff;
    border-radius: 12px;
    padding: 13px 25px;
    font-size: 16px;
    font-weight: 700;

    transition: all 0.3s ease;
}

/* Button hover */
.stButton > button:hover {
    transform: translateY(-4px);
    box-shadow: 0 0 25px rgba(111,80,255,0.65);
    border-color: #33d5ff;
    color: white;
}

/* Divider */
hr {
    border-color: rgba(130,120,255,0.3);
}

/* Animations */
@keyframes fadeDown {
    from {
        opacity: 0;
        transform: translateY(-25px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Info and success messages */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Footer */
.footer {
    text-align: center;
    color: #727d9f;
    font-size: 13px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div style="
    text-align:center;
    color:#8d7aff;
    font-size:13px;
    letter-spacing:4px;
    font-weight:bold;
">
    ✦ NEXT GENERATION AI TECHNOLOGY ✦
</div>

<div class="main-title">
    AI <span class="gradient-text">RESUME SCORER</span>
</div>

<div class="subtitle">
    Analyze your resume. Discover your potential.
    Get closer to your dream job.
</div>
""", unsafe_allow_html=True)


# ==========================================
# INTERACTIVE 3D RESUME SCENE
# ==========================================

three_d_scene = """
<!DOCTYPE html>
<html>
<head>
<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: transparent;
    overflow: hidden;
}

#scene {
    width: 100%;
    height: 340px;
    cursor: grab;
}

#scene:active {
    cursor: grabbing;
}
</style>
</head>

<body>

<div id="scene"></div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<script>

const container = document.getElementById("scene");

if (typeof THREE !== "undefined") {

    const scene = new THREE.Scene();

    const camera = new THREE.PerspectiveCamera(
        45,
        container.clientWidth / container.clientHeight,
        0.1,
        100
    );

    camera.position.z = 6;

    const renderer = new THREE.WebGLRenderer({
        antialias: true,
        alpha: true
    });

    renderer.setSize(
        container.clientWidth,
        container.clientHeight
    );

    renderer.setPixelRatio(
        Math.min(window.devicePixelRatio, 2)
    );

    container.appendChild(renderer.domElement);


    // Lighting

    const ambient = new THREE.AmbientLight(
        0xffffff,
        1.1
    );

    scene.add(ambient);

    const purpleLight = new THREE.PointLight(
        0x8755ff,
        3,
        15
    );

    purpleLight.position.set(-3, 2, 4);
    scene.add(purpleLight);

    const blueLight = new THREE.PointLight(
        0x00cfff,
        3,
        15
    );

    blueLight.position.set(3, -2, 4);
    scene.add(blueLight);


    // Resume group

    const resume = new THREE.Group();
    scene.add(resume);


    // 3D document body

    const documentGeometry = new THREE.BoxGeometry(
        2.1,
        2.8,
        0.12
    );

    const documentMaterial = new THREE.MeshStandardMaterial({
        color: 0x171b38,
        metalness: 0.65,
        roughness: 0.3
    });

    const documentCard = new THREE.Mesh(
        documentGeometry,
        documentMaterial
    );

    resume.add(documentCard);


    // Resume front design using canvas

    const canvas = document.createElement("canvas");

    canvas.width = 600;
    canvas.height = 800;

    const ctx = canvas.getContext("2d");

    ctx.fillStyle = "#151a36";
    ctx.fillRect(0, 0, 600, 800);

    ctx.fillStyle = "#a68aff";
    ctx.fillRect(45, 55, 510, 10);

    ctx.fillStyle = "#ffffff";
    ctx.font = "bold 52px Arial";
    ctx.fillText("MY RESUME", 45, 145);

    ctx.fillStyle = "#24d5ff";
    ctx.font = "bold 27px Arial";
    ctx.fillText("PROFESSIONAL PROFILE", 45, 210);

    ctx.fillStyle = "#c2c9e9";
    ctx.font = "22px Arial";

    ctx.fillText("Skills & Experience", 45, 285);
    ctx.fillText("Education", 45, 390);
    ctx.fillText("Projects", 45, 495);

    ctx.fillStyle = "#7655ff";

    for (let i = 0; i < 4; i++) {
        ctx.fillRect(45, 315 + i * 18, 350 - i * 30, 6);
        ctx.fillRect(45, 420 + i * 18, 300 - i * 25, 6);
        ctx.fillRect(45, 525 + i * 18, 330 - i * 25, 6);
    }

    const texture = new THREE.CanvasTexture(canvas);

    const frontMaterial = new THREE.MeshBasicMaterial({
        map: texture
    });

    const front = new THREE.Mesh(
        new THREE.PlaneGeometry(2.04, 2.74),
        frontMaterial
    );

    front.position.z = 0.066;
    resume.add(front);


    // Glowing outline

    const edges = new THREE.EdgesGeometry(
        documentGeometry
    );

    const outline = new THREE.LineSegments(
        edges,
        new THREE.LineBasicMaterial({
            color: 0x9b7bff
        })
    );

    resume.add(outline);


    // Floating particles

    const particleCount = 180;

    const particlePositions = new Float32Array(
        particleCount * 3
    );

    for (let i = 0; i < particleCount; i++) {

        particlePositions[i * 3] =
            (Math.random() - 0.5) * 10;

        particlePositions[i * 3 + 1] =
            (Math.random() - 0.5) * 7;

        particlePositions[i * 3 + 2] =
            (Math.random() - 0.5) * 5;
    }

    const particleGeometry = new THREE.BufferGeometry();

    particleGeometry.setAttribute(
        "position",
        new THREE.BufferAttribute(
            particlePositions,
            3
        )
    );

    const particleMaterial = new THREE.PointsMaterial({
        color: 0x8b7bff,
        size: 0.025,
        transparent: true,
        opacity: 0.8
    });

    const particles = new THREE.Points(
        particleGeometry,
        particleMaterial
    );

    scene.add(particles);


    // Mouse interaction

    let mouseX = 0;
    let mouseY = 0;

    container.addEventListener("pointermove", (event) => {

        const rect = container.getBoundingClientRect();

        mouseX = (
            (event.clientX - rect.left) /
            rect.width - 0.5
        );

        mouseY = (
            (event.clientY - rect.top) /
            rect.height - 0.5
        );

    });


    // Animation

    function animate() {

        requestAnimationFrame(animate);

        const time = Date.now() * 0.001;

        resume.rotation.y +=
            (mouseX * 0.65 - resume.rotation.y) * 0.035;

        resume.rotation.x +=
            (-mouseY * 0.45 - resume.rotation.x) * 0.035;

        resume.position.y =
            Math.sin(time * 1.2) * 0.12;

        particles.rotation.y += 0.0008;

        particles.rotation.x += 0.0003;

        renderer.render(scene, camera);
    }

    animate();


    // Responsive scene

    window.addEventListener("resize", () => {

        const width = container.clientWidth;
        const height = container.clientHeight;

        camera.aspect = width / height;
        camera.updateProjectionMatrix();

        renderer.setSize(width, height);

    });

} else {

    container.innerHTML =
        "<p style='color:white;text-align:center;padding:100px 0'>3D scene requires an internet connection.</p>";

}

</script>

</body>
</html>
"""

components.html(
    three_d_scene,
    height=350,
    scrolling=False
)


# ==========================================
# PROJECT DESCRIPTION
# ==========================================

st.markdown("""
<div style="
    text-align:center;
    color:#aab4d5;
    font-size:15px;
    padding:5px;
">
    Upload your resume and compare it with a job description
    using intelligent AI technology.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==========================================
# RESUME UPLOAD AND JOB DESCRIPTION
# ==========================================

left_column, right_column = st.columns(2, gap="large")


with left_column:

    st.subheader("📄 Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Choose your resume (PDF)",
        type=["pdf"],
        help="Upload a text-based PDF resume."
    )


with right_column:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here:",
        placeholder=(
            "Enter job responsibilities, "
            "required skills and qualifications..."
        ),
        height=200
    )


st.divider()


# ==========================================
# ANALYZE BUTTON
# ==========================================

st.markdown("""
<div style="text-align:center;color:#b7c0df;">
    READY TO ANALYZE YOUR RESUME?
</div>
""", unsafe_allow_html=True)

if st.button("🔍 ANALYZE MY RESUME", type="primary"):

    if uploaded_file is None:

        st.warning("Please upload your resume first.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            # Read PDF file

            pdf_reader = PdfReader(uploaded_file)

            # Extract text from all pages

            resume_text = "\n".join(
                page.extract_text() or ""
                for page in pdf_reader.pages
            )

            if not resume_text.strip():

                st.warning(
                    "No readable text found. "
                    "Please upload a text-based PDF."
                )

            else:

                st.success(
                    "Resume uploaded and text extracted successfully!"
                )

                st.subheader("📋 Extracted Resume Text")

                st.text_area(
                    "Resume Content:",
                    value=resume_text,
                    height=300
                )

                st.info(
                    "PDF extraction is working! "
                    "Gemini AI analysis will be added next."
                )

        except Exception as e:

            st.error(
                f"Unable to read PDF: {e}"
            )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<hr>

<div class="footer">
    ✦ AI RESUME SCORER ✦
    <br>
    Powered by Python • Streamlit • Three.js
    <br><br>
    Intelligent Resume Analysis System
</div>
""", unsafe_allow_html=True)
