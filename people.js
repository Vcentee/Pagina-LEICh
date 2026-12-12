// Fuente única de datos para el directorio y el carrusel de Inicio.
(() => {
const LEICH_PEOPLE = [
    { name: "Lucas de Groote", role: "Estudiante de Pregrado", research: ["Flujo en sistemas abiertos"], email: "lucasdegrootea@gmail.com" },
    { name: "Lucas de la Fuente", role: "Estudiante de Pregrado", research: ["Flujo en sistemas abiertos"], email: "lucas.delafuente.a@mail.pucv.cl" },
    { name: "Felipe Galarce", role: "Académico", research: ["Hemodinámica", "Reconstrucción de estados dinámicos"], email: "felipe.galarce@pucv.cl", cv: "../CVs/FelipeGalarceCV.pdf" },
    { name: "Jackelline Gonzales", role: "Académico", research: [], email: "jackelline.gonzalez@pucv.cl" },
    { name: "Felipe Muñoz", role: "Académico", research: [], email: "felipe.munoz@pucv.cl" },
    { name: "Guillermo Olivares", role: "Colaborador", research: ["Modelación atmosférica y calidad del aire"], email: "guillermo.olivares@pucv.cl" },
    { name: "Mauricio Portilla", role: "Estudiante de Postgrado", research: ["Gemelos digitales", "Reconstrucción de estados dinámicos"], email: "mauricio.portilla.n@mail.pucv.cl" },
    { name: "Bastián Ramirez", role: "Estudiante de Pregrado", research: ["Flujo de sistemas cerrados"], email: "bastian.ramirez.d@mail.pucv.cl" },
    { name: "Vicente Salas", role: "Estudiante de Pregrado", research: ["Gemelos digitales"], email: "vicente.salas.p@mail.pucv.cl" }
];

const createPersonResearchIcon = () => {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("class", "person-research-icon");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "2");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");
    const paths = ["M12 5v16", "M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z"];
    paths.forEach(d => {
        const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
        path.setAttribute("d", d);
        svg.append(path);
    });
    return svg;
};

const createPersonPhoto = () => {
    const photo = document.createElement("div");
    photo.className = "person-photo";
    photo.setAttribute("aria-hidden", "true");
    return photo;
};

const createPersonCard = (person, isHomeCard = false) => {
    const card = document.createElement("article");
    card.className = isHomeCard ? "home-person-card" : "person-card";
    if (!isHomeCard) {
        card.dataset.name = person.name;
        card.dataset.role = person.role;
        card.dataset.research = person.research.join("|");
    }
    card.append(createPersonPhoto());

    const name = document.createElement(isHomeCard ? "h3" : "h2");
    name.className = isHomeCard ? "home-person-name" : "person-name";
    name.textContent = person.name;
    card.append(name);

    const role = document.createElement("p");
    role.className = "person-role";
    role.textContent = person.role;
    card.append(role);

    person.research.forEach(line => {
        const research = document.createElement("p");
        research.className = "person-research";
        research.textContent = line;
        card.append(research);
    });

    if (!isHomeCard) {
        const links = document.createElement("div");
        links.className = "person-links";

        if (person.email) {
            const email = document.createElement("a");
            email.className = "person-contact";
            email.href = `mailto:${person.email}`;
            email.setAttribute("aria-label", `Enviar correo a ${person.name}`);
            const mailIcon = document.createElement("img");
            mailIcon.src = "../Icons/Mail.svg";
            mailIcon.alt = "";
            email.append(mailIcon);
            links.append(email);
        }

        if (person.cv) {
            const cv = document.createElement("a");
            cv.className = "person-contact";
            cv.href = person.cv;
            cv.setAttribute("aria-label", `Ver CV de ${person.name}`);
            cv.title = `Ver CV de ${person.name}`;
            const cvIcon = document.createElement("img");
            cvIcon.src = "../Icons/CV.svg";
            cvIcon.alt = "";
            cv.append(cvIcon);
            links.append(cv);
        }

        if (person.research.length) {
            const researchLink = document.createElement("a");
            researchLink.className = "person-contact person-contact--research";
            researchLink.href = `investigacion.html?persona=${encodeURIComponent(person.name)}`;
            researchLink.setAttribute("aria-label", `Ver investigaciones de ${person.name}`);
            researchLink.append(createPersonResearchIcon());
            links.append(researchLink);
        }

        if (links.childElementCount) card.append(links);
    }

    return card;
};

const peopleGrid = document.getElementById("people-grid");
if (peopleGrid) LEICH_PEOPLE.forEach(person => peopleGrid.append(createPersonCard(person)));

const homePeopleTrack = document.querySelector(".home-people-track");
if (homePeopleTrack) LEICH_PEOPLE.forEach(person => homePeopleTrack.append(createPersonCard(person, true)));
})();
