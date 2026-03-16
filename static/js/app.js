let page = 1
let limit = 15

async function loadRecipes(){

limit = document.getElementById("limitSelect").value

let res = await fetch(`/api/recipes?page=${page}&limit=${limit}`)

let data = await res.json()

renderTable(data.data)

document.getElementById("pageNumber").innerText = "Page " + page

}
function renderTable(recipes){
let body = document.getElementById("tableBody")
body.innerHTML = ""
recipes.forEach(r=>{
let stars = "★".repeat(Math.round(r.rating))
body.innerHTML += `

<tr onclick='openDrawer(${JSON.stringify(r)})'>

<td>${r.title}</td>
<td>${r.cuisine}</td>
<td class="star">${stars}</td>
<td>${r.total_time}</td>
<td>${r.serves}</td>

</tr>`
})

}
function nextPage(){
page++
loadRecipes()
}
function prevPage(){

if(page>1){
page--
loadRecipes()
}
}
function openDrawer(recipe){
document.getElementById("drawer").classList.add("open")
document.getElementById("drawerTitle").innerText =
recipe.title + " (" + recipe.cuisine + ")"

document.getElementById("description").innerText = recipe.description
document.getElementById("totalTime").innerText =
"Total Time: " + recipe.total_time

document.getElementById("prepTime").innerText =
"Prep Time: " + recipe.prep_time

document.getElementById("cookTime").innerText =
"Cook Time: " + recipe.cook_time

let nutrition = recipe.nutrients
let table = document.getElementById("nutritionTable")

table.innerHTML = ""

for(let key in nutrition){

table.innerHTML += `<tr><td>${key}</td><td>${nutrition[key]}</td></tr>`

}
}
function closeDrawer(){
document.getElementById("drawer").classList.remove("open")

}
function toggleTime(){
let div = document.getElementById("extraTime")

div.style.display = div.style.display === "none" ? "block" : "none"
}
function changePage(step) {
    const newPage = currentPage + step;
    if (newPage > 0) loadPage(newPage);
}
loadRecipes()
loadPage(1);