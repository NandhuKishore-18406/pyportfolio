# Full updated portfolio generator with:
# - fullscreen sections
# - cinematic hero
# - interactive projects
# - categorized skills
# - nerd font icons
# - expandable expertise bars
# - responsive layout
#
# Run:
# python pyportfolio.py data.json

import json
import sys
from pathlib import Path
from string import Template

DIST_DIR = Path("dist")

DEFAULT_IMAGE = (
    "https://images.unsplash.com/photo-1515879218367-8466d910aaa4"
    "?q=80&w=2000&auto=format&fit=crop"
)

HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<title>$name | Portfolio</title>

<link rel="stylesheet" href="style.css">

<link rel="preconnect"
      href="https://fonts.googleapis.com">

<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap"
      rel="stylesheet">

</head>

<body>

<div class="noise"></div>

<nav class="navbar">

    <div class="logo">
        $name
    </div>

    <div class="nav-links">
        <a href="#hero">Home</a>
        <a href="#about">About</a>
        <a href="#projects">Projects</a>
        <a href="#skills">Skills</a>
        <a href="#contact">Contact</a>
    </div>

</nav>



<section class="hero fullscreen-section"
         id="hero">

    <img src="$hero_image"
         class="hero-image">

    <div class="hero-overlay"></div>

    <div class="hero-content">

        <div class="hero-badge">
            AVAILABLE FOR WORK
        </div>

        <h1>$name</h1>

        <p>$tagline</p>

    </div>

</section>



<section class="fullscreen-section about-section"
         id="about">

    <div class="section-container">

        <div class="section-label">
            ABOUT
        </div>

        <div class="about-grid">

            <h2>
                Building modern digital experiences with clean engineering.
            </h2>

            <p>
                $about
            </p>

        </div>

    </div>

</section>



<section class="fullscreen-section project-section"
         id="projects">

    <div class="project-layout">

        <div class="project-sidebar">

            <div class="section-label">
                PROJECTS
            </div>

            $project_list

        </div>


        <div class="project-preview">

            <div class="project-preview-image-wrapper">

                <img id="preview-image"
                     src="$default_project_image"
                     class="project-preview-image">

            </div>

            <div class="project-preview-content">

                <h2 id="preview-title">
                    Select a project
                </h2>

                <p id="preview-description">
                    Project details will appear here.
                </p>

                <div class="preview-links">

                    <a id="preview-github"
                       target="_blank">
                        GitHub
                    </a>

                    <a id="preview-live"
                       target="_blank">
                        Live
                    </a>

                </div>

            </div>

        </div>

    </div>

</section>



<section class="fullscreen-section skills-section"
         id="skills">

    <div class="skills-container">

        <div class="skills-left">

            <div class="section-label">
                STACK
            </div>

            <h2 class="skills-heading">
                Technologies and tools I use to build scalable systems.
            </h2>

        </div>

        <div class="skills-right">

            $skills

        </div>

    </div>

</section>



<section class="fullscreen-section contact-section"
         id="contact">

    <div class="contact-wrapper">

        <div>

            <div class="section-label">
                CONTACT
            </div>

            <h2>
                Let's build something meaningful.
            </h2>

        </div>

        <div class="contact-links">

            $contacts

        </div>

    </div>

</section>



<script>

const projects = $projects_json;

</script>

<script src="script.js"></script>

</body>

</html>
"""


CSS_TEMPLATE = r"""
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

:root{
    --bg:#050816;
    --surface:rgba(255,255,255,0.05);
    --border:rgba(255,255,255,0.08);
    --text:#ffffff;
    --muted:rgba(255,255,255,0.68);
}

html{
    scroll-behavior:smooth;
}

body{
    font-family:'Inter',sans-serif;
    background:var(--bg);
    color:var(--text);
    overflow-x:hidden;
}

.noise{
    position:fixed;
    inset:0;

    background-image:
        radial-gradient(rgba(255,255,255,0.03) 1px,
        transparent 1px);

    background-size:4px 4px;

    opacity:0.18;

    pointer-events:none;

    z-index:9999;
}

.fullscreen-section{
    min-height:100vh;
    width:100%;
    display:flex;
    align-items:center;
    justify-content:center;
    position:relative;
    padding:6rem;
}

.navbar{
    position:fixed;
    top:0;
    width:100%;
    z-index:99999;

    display:flex;
    justify-content:space-between;
    align-items:center;

    padding:1.3rem 3rem;

    backdrop-filter:blur(20px);

    background:rgba(5,8,22,0.3);

    border-bottom:1px solid rgba(255,255,255,0.05);
}

.logo{
    font-weight:700;
    letter-spacing:0.12em;
}

.nav-links{
    display:flex;
    gap:2rem;
}

.nav-links a{
    text-decoration:none;
    color:var(--muted);
    transition:0.25s ease;
}

.nav-links a:hover{
    color:white;
}

.hero{
    overflow:hidden;
}

.hero-image{
    position:absolute;
    inset:0;

    width:100%;
    height:100%;

    object-fit:cover;

    transform:scale(1.08);

    filter:
        brightness(0.45)
        saturate(1.1);

    animation:heroZoom 16s ease-in-out infinite alternate;
}

.hero-overlay{
    position:absolute;
    inset:0;

    background:
        linear-gradient(
            to bottom,
            rgba(0,0,0,0.2),
            rgba(5,8,22,0.96)
        );
}

.hero-content{
    position:relative;
    z-index:5;
    text-align:center;
}

.hero-badge{
    display:inline-block;

    padding:0.8rem 1rem;

    border-radius:999px;

    background:rgba(255,255,255,0.06);

    border:1px solid rgba(255,255,255,0.08);

    margin-bottom:2rem;

    letter-spacing:0.16em;

    font-size:0.8rem;
}

.hero h1{
    font-size:clamp(4rem,12vw,9rem);
    line-height:0.9;
    margin-bottom:1.5rem;
}

.hero p{
    color:var(--muted);
    font-size:1.2rem;
}

.section-container{
    width:min(1500px,95%);
}

.section-label{
    letter-spacing:0.2em;
    font-size:0.8rem;
    color:rgba(255,255,255,0.4);
    margin-bottom:2rem;
}

.about-grid{
    display:grid;
    grid-template-columns:1.2fr 1fr;
    gap:7rem;
}

.about-grid h2{
    font-size:clamp(3rem,5vw,6rem);
    line-height:0.95;
}

.about-grid p{
    color:var(--muted);
    line-height:2;
    font-size:1.15rem;
}

.project-layout{
    width:100%;
    height:100vh;
    display:grid;
    grid-template-columns:420px 1fr;
}

.project-sidebar{
    border-right:1px solid rgba(255,255,255,0.06);

    padding:
        8rem
        2rem
        4rem
        2rem;

    overflow-y:auto;
}

.project-item{
    padding:
        1.4rem
        1rem;

    border-radius:18px;

    margin-bottom:1rem;

    cursor:pointer;

    transition:0.3s ease;

    border:1px solid transparent;
}

.project-item:hover{
    background:rgba(255,255,255,0.04);
}

.project-item.active{
    background:rgba(255,255,255,0.06);
    border-color:rgba(255,255,255,0.08);
}

.project-item h3{
    margin-bottom:0.5rem;
    font-size:1.1rem;
}

.project-item p{
    color:var(--muted);
    font-size:0.92rem;
}

.project-preview{
    display:flex;
    flex-direction:column;
    justify-content:center;
    padding:4rem;
}

.project-preview-image-wrapper{
    width:100%;
    height:60vh;

    border-radius:30px;

    overflow:hidden;

    margin-bottom:2rem;

    background:rgba(255,255,255,0.04);

    border:1px solid rgba(255,255,255,0.08);
}

.project-preview-image{
    width:100%;
    height:100%;
    object-fit:cover;
    transition:opacity 0.4s ease;
}

.project-preview-content{
    width:min(800px,100%);
}

.project-preview-content h2{
    font-size:clamp(2rem,5vw,4rem);
    margin-bottom:1rem;
}

.project-preview-content p{
    color:var(--muted);
    line-height:1.9;
    font-size:1.05rem;
}

.preview-links{
    display:flex;
    gap:1rem;
    margin-top:2rem;
}

.preview-links a{
    text-decoration:none;
    color:white;

    padding:
        1rem
        1.4rem;

    border-radius:14px;

    background:rgba(255,255,255,0.06);

    border:1px solid rgba(255,255,255,0.08);

    transition:0.25s ease;
}

.preview-links a:hover{
    transform:translateY(-3px);
}

.skills-container{
    width:min(1600px,95%);
    display:grid;
    grid-template-columns:0.9fr 1.1fr;
    gap:8rem;
    align-items:center;
}

.skills-heading{
    font-size:clamp(3rem,5vw,6rem);
    line-height:0.95;
}

.skills-right{
    display:flex;
    flex-direction:column;
    gap:2rem;
}

.skill-category{
    border:1px solid rgba(255,255,255,0.06);

    border-radius:30px;

    background:rgba(255,255,255,0.03);

    overflow:hidden;

    backdrop-filter:blur(20px);
}

.skill-category-header{
    padding:
        1.5rem
        2rem;

    border-bottom:
        1px solid rgba(255,255,255,0.05);

    font-size:1rem;

    letter-spacing:0.15em;

    color:rgba(255,255,255,0.5);
}

.skill-list{
    display:flex;
    flex-direction:column;
}

.skill-item{
    padding:
        1.4rem
        2rem;

    cursor:pointer;

    transition:0.25s ease;

    border-bottom:
        1px solid rgba(255,255,255,0.04);
}

.skill-item:last-child{
    border-bottom:none;
}

.skill-item:hover{
    background:rgba(255,255,255,0.04);
}

.skill-top{
    display:flex;
    justify-content:space-between;
    align-items:center;
}

.skill-main{
    display:flex;
    align-items:center;
    gap:1rem;
}

.skill-icon{
    font-size:1.6rem;

    width:45px;
    height:45px;

    border-radius:14px;

    display:flex;
    justify-content:center;
    align-items:center;

    background:rgba(255,255,255,0.05);

    border:
        1px solid rgba(255,255,255,0.06);
}

.skill-name{
    font-size:1rem;
    font-weight:500;
}

.skill-percent{
    color:rgba(255,255,255,0.45);
    font-size:0.9rem;
}

.skill-bar-wrapper{
    width:100%;
    height:8px;

    border-radius:999px;

    overflow:hidden;

    background:
        rgba(255,255,255,0.05);

    margin-top:1rem;

    opacity:0;

    max-height:0;

    transition:
        opacity 0.3s ease,
        max-height 0.3s ease;
}

.skill-item.active .skill-bar-wrapper{
    opacity:1;
    max-height:20px;
}

.skill-bar{
    height:100%;
    width:0%;

    border-radius:999px;

    background:
        linear-gradient(
            90deg,
            #6ea8fe,
            #c084fc
        );

    transition:width 0.7s ease;
}

.contact-wrapper{
    width:min(1400px,95%);

    display:flex;
    justify-content:space-between;
    align-items:center;

    gap:5rem;
}

.contact-wrapper h2{
    font-size:clamp(3rem,5vw,6rem);
    line-height:0.95;
}

.contact-links{
    display:flex;
    flex-wrap:wrap;
    gap:1rem;
}

.contact-links a{
    text-decoration:none;
    color:white;

    padding:
        1rem
        1.5rem;

    border-radius:16px;

    background:rgba(255,255,255,0.05);

    border:1px solid rgba(255,255,255,0.08);

    transition:0.25s ease;
}

.contact-links a:hover{
    transform:translateY(-3px);
}

@keyframes heroZoom{

    from{
        transform:scale(1.08);
    }

    to{
        transform:scale(1.16);
    }
}

@media(max-width:1200px){

    .skills-container{
        grid-template-columns:1fr;
        gap:4rem;
    }

    .project-layout{
        grid-template-columns:1fr;
    }

    .project-sidebar{
        border-right:none;
        border-bottom:1px solid rgba(255,255,255,0.06);
    }

    .about-grid,
    .contact-wrapper{
        grid-template-columns:1fr;
        flex-direction:column;
    }
}

@media(max-width:768px){

    .fullscreen-section{
        padding:2rem;
    }

    .nav-links{
        display:none;
    }

    .hero h1{
        font-size:4rem;
    }

    .project-preview-image-wrapper{
        height:40vh;
    }

    .skills-heading,
    .about-grid h2,
    .contact-wrapper h2{
        font-size:3rem;
    }
}
"""


JS_TEMPLATE = r"""
const projectItems =
    document.querySelectorAll('.project-item');

const previewImage =
    document.getElementById('preview-image');

const previewTitle =
    document.getElementById('preview-title');

const previewDescription =
    document.getElementById('preview-description');

const previewGithub =
    document.getElementById('preview-github');

const previewLive =
    document.getElementById('preview-live');


function loadProject(index){

    const project = projects[index];

    previewImage.style.opacity = 0;

    setTimeout(() => {

        previewImage.src = project.images[0];

        previewTitle.textContent =
            project.title;

        previewDescription.textContent =
            project.description;

        previewGithub.href =
            project.github;

        previewLive.href =
            project.live;

        previewImage.style.opacity = 1;

    }, 200);


    projectItems.forEach(item => {
        item.classList.remove('active');
    });

    projectItems[index].classList.add('active');
}


projectItems.forEach((item, index) => {

    item.addEventListener('click', () => {

        loadProject(index);

    });

});


if(projects.length > 0){
    loadProject(0);
}



const skillItems =
    document.querySelectorAll('.skill-item');


skillItems.forEach(item => {

    item.addEventListener('click', () => {

        const alreadyActive =
            item.classList.contains('active');


        skillItems.forEach(i => {

            i.classList.remove('active');

            i.querySelector('.skill-bar')
             .style.width = '0%';

        });


        if(!alreadyActive){

            item.classList.add('active');

            const level =
                item.dataset.level;

            item.querySelector('.skill-bar')
                .style.width = level + '%';
        }

    });

});
"""


def build_project_list(projects):

    items = []

    for index, project in enumerate(projects):

        items.append(f"""
        <div class="project-item"
             data-index="{index}">

            <h3>{project["title"]}</h3>

            <p>{project["short_description"]}</p>

        </div>
        """)

    return "\n".join(items)


def build_contacts(contact):

    links = []

    for key, value in contact.items():

        links.append(
            f'<a href="{value}" target="_blank">{key}</a>'
        )

    return "\n".join(links)


def build_skills(skill_data):

    html = []

    for category, skills in skill_data.items():

        items = []

        for skill in skills:

            items.append(f'''
            <div class="skill-item"
                 data-level="{skill["level"]}">

                <div class="skill-top">

                    <div class="skill-main">

                        <div class="skill-icon">
                            {skill["icon"]}
                        </div>

                        <div class="skill-name">
                            {skill["name"]}
                        </div>

                    </div>

                    <div class="skill-percent">
                        {skill["level"]}%
                    </div>

                </div>

                <div class="skill-bar-wrapper">

                    <div class="skill-bar"></div>

                </div>

            </div>
            ''')

        category_html = f'''
        <div class="skill-category">

            <div class="skill-category-header">
                {category}
            </div>

            <div class="skill-list">

                {"".join(items)}

            </div>

        </div>
        '''

        html.append(category_html)

    return "\n".join(html)


def generate_portfolio(data):

    DIST_DIR.mkdir(exist_ok=True)

    projects = data.get("projects", [])

    default_project_image = (
        projects[0]["images"][0]
        if projects and projects[0]["images"]
        else data.get("hero_image", DEFAULT_IMAGE)
    )

    template = Template(HTML_TEMPLATE)

    html = template.safe_substitute(

        name=data.get("name", "Portfolio"),

        tagline=data.get("tagline", ""),

        about=data.get("about", ""),

        hero_image=data.get(
            "hero_image",
            DEFAULT_IMAGE
        ),

        project_list=build_project_list(projects),

        default_project_image=default_project_image,

        projects_json=json.dumps(projects),

        skills=build_skills(
            data.get("skills", {})
        ),

        contacts=build_contacts(
            data.get("contact", {})
        )
    )

    with open(
        DIST_DIR / "index.html",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(html)

    with open(
        DIST_DIR / "style.css",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(CSS_TEMPLATE)

    with open(
        DIST_DIR / "script.js",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(JS_TEMPLATE)

    print("\nPortfolio generated successfully.")
    print("Open dist/index.html")


def load_json(path):

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():

    if len(sys.argv) < 2:

        print(
            "Usage:\n"
            "python pyportfolio.py data.json"
        )

        return

    json_path = Path(sys.argv[1])

    if not json_path.exists():

        print("JSON file not found.")
        return

    data = load_json(json_path)

    generate_portfolio(data)


if __name__ == "__main__":
    main()