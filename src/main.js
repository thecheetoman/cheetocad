import './style.css'
import projects from './projects.json'
const projectContainer = document.querySelector('.projects')
for(let eachProject of projects){
    const card = document.createElement('div')
    card.className = 'project-card'
    const img = document.createElement('img')
    img.className = 'project-image'
    img.src = eachProject.image
    img.alt = `${eachProject.title} preview`
    card.appendChild(img)
    const title = document.createElement('h3')
    title.textContent = eachProject.title
    const description = document.createElement('p')
    description.textContent = eachProject.description
    const link = document.createElement('a')
    link.className = 'project-link'
    link.href = eachProject.link
    link.textContent = 'View project'
    card.append(title, img, description, link)
    projectContainer.appendChild(card)
}