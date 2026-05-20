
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
