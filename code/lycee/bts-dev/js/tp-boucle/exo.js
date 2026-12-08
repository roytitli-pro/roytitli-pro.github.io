//1
for (let i = 1; i <= 10; i++) {
    console.log(`1 x ${i} = ${1 * i}`);
}
for (let i = 1; i <= 10; i++) {
    console.log(`2 x ${i} = ${2 * i}`);
}   
for (let i = 1; i <= 10; i++) {
    console.log(`3 x ${i} = ${3 * i}`);
}
for (let i = 1; i <= 10; i++) {
    console.log(`5 x ${i} = ${5 * i}`);
}
for (let i = 1; i <= 10; i++) {
    console.log(`8 x ${i} = ${8 * i}`);
}

//3
let i = 1;
while (true) {
    console.log(`5 x ${i} = ${5 * i}`);
    i++;
    if (i > 10) {
        break; // J'ai utilisé une condition if pour vérifier si i est supérieur à 10, et j'ai utilisé "break" pour sortir de la boucle.
    }
}

//4
let numbers = [1,2,3,4,5,6,7,8,9,10];
let multipliedByFive = numbers.map(function(num) {
    return num * 5;
});
console.log(multipliedByFive);

//5
let obj = {a: '42', b: '42'};
let result = parseInt(obj.a) * parseInt(obj.b);
console.log(result);    

//6
let nbr = [5, 4, 3, 2, 1];
for (let i = 0; i < nbr.length; i++) {
    for (let j = 0; j < nbr.length - i - 1; j++) {
        if (nbr[j] > nbr[j + 1]) {
            let temp = nbr[j];
            nbr[j] = nbr[j + 1];
            nbr[j + 1] = temp;
        }
    }
}
console.log(nbr);

//7 Maquillages
let products = [
    {
        name: "Rouge à lèvres",
        price: 15.99,
        description: "Un rouge à lèvres vibrant pour des lèvres éclatantes.",
        image: "lien_vers_image_rouge_a_levres.jpg",
        link: "lien_vers_produit_rouge_a_levres.html",
        sizes: ["Standard"],
        colors: ["Rouge", "Rose", "Nude"]
    },
    {
        name: "Fond de teint",  
        price: 29.99,
        description: "Un fond de teint léger pour un teint parfait toute la journée.",
        image: "lien_vers_image_fond_de_teint.jpg",
        link: "lien_vers_produit_fond_de_teint.html",
        sizes: ["S", "M", "L", "XL"],
        colors: ["Beige Clair", "Beige Moyen", "Beige Foncé"]
    },
    {
        name: "Mascara",
        price: 12.99,
        description: "Un mascara volumisant pour des cils épais et longs.",
        image: "lien_vers_image_mascara.jpg",
        link: "lien_vers_produit_mascara.html", 
        sizes: ["Standard"],
        colors: ["Noir", "Brun"]
    },
    {   
        name: "Palette de fards à paupières",
        price: 24.99,
        description: "Une palette de fards à paupières avec des couleurs variées pour toutes les occasions.",   
        image: "lien_vers_image_palette_fards_a_paupieres.jpg",
        link: "lien_vers_produit_palette_fards_a_paupieres.html",
        sizes: ["Standard"],    
        colors: ["Neutres", "Vifs", "Métalliques"]
    },
    {
        name: "Blush",
        price: 14.99,
        description: "Un blush pour des joues éclatantes et naturelles.",   
        image: "lien_vers_image_blush.jpg",
        link: "lien_vers_produit_blush.html",
        sizes: ["Standard"],
        colors: ["Rose", "Pêche", "Corail"]
    },
    {
        name: "Crayon à sourcils",
        price: 9.99,
        description: "Un crayon à sourcils pour des sourcils parfaitement définis.",   
        image: "lien_vers_image_crayon_a_sourcils.jpg", 
        link: "lien_vers_produit_crayon_a_sourcils.html",
        sizes: ["Standard"],
        colors: ["Brun Clair", "Brun Foncé", "Noir"]
    },
    {
        name: "Vernis à ongles",
        price: 7.99,
        description: "Un vernis à ongles longue tenue avec une finition brillante.",   
        image: "lien_vers_image_vernis_a_ongles.jpg",   
        link: "lien_vers_produit_vernis_a_ongles.html",
        sizes: ["Standard"],
        colors: ["Rouge", "Rose", "Bleu", "Vert", "Nude"]
    },
    {
        name: "Démaquillant",
        price: 11.99,
        description: "Un démaquillant doux pour éliminer efficacement le maquillage.",   
        image: "lien_vers_image_demaquillant.jpg",  
        link: "lien_vers_produit_demaquillant.html",
        sizes: ["Standard"],
        colors: ["Transparent"]
    },
    {
        name: "Spray fixateur de maquillage",
        price: 13.99,
        description: "Un spray fixateur pour maintenir le maquillage en place toute la journée.",   
        image: "lien_vers_image_spray_fixateur.jpg",
        link: "lien_vers_produit_spray_fixateur.html",
        sizes: ["Standard"],
        colors: ["Transparent"]
    },
    {
        name: "Pinceaux de maquillage",
        price: 19.99,
        description: "Un ensemble de pinceaux de maquillage pour une application précise et professionnelle.",   
        image: "lien_vers_image_pinceaux_maquillage.jpg",
        link: "lien_vers_produit_pinceaux_maquillage.html",
        sizes: ["Standard"]
    }
];  
console.log(products);

// Display products in HTML
const productList = document.getElementById('product-list');
for (let i = 0; i < products.length; i++) {
    // Create list item
    const li = document.createElement('li');
    li.className = 'product';
    
    // Create product HTML
    li.innerHTML = `
        <h2 class="product-name">${products[i].name}</h2>
        <p class="product-price">Prix: ${products[i].price}€</p>
        <p class="product-description">${products[i].description}</p>
        <p class="product-sizes">Tailles: ${products[i].sizes.join(", ")}</p>
        ${products[i].colors ? `<p class="product-colors">Couleurs: ${products[i].colors.join(", ")}</p>` : ''}
    `;
    
    // Add to list
    productList.appendChild(li);
    
    // Console output (kept for reference)
    console.log(`Produit: ${products[i].name}`);
    console.log(`Prix: $${products[i].price}`);
    console.log(`Description: ${products[i].description}`);
    console.log(`Image: ${products[i].image}`);
    console.log(`Lien: ${products[i].link}`);
    console.log(`Tailles disponibles: ${products[i].sizes.join(", ")}`);
    if (products[i].colors) {
        console.log(`Couleurs disponibles: ${products[i].colors.join(", ")}`);
    }
    console.log("---------------------------");
}

