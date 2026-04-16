function addItem(mealType){

const container = document.getElementById(mealType + "-items");

const div = document.createElement("div");

div.classList.add("menu-item");

div.innerHTML = `
<input 
type="text" 
name="${mealType}" 
placeholder="Enter item"
class="menu-input"
required>

<button 
type="button"
class="remove-btn"
onclick="removeItem(this)">
Remove
</button>
`;

container.appendChild(div);

}

function removeItem(button){

const item = button.parentElement;

item.remove();

}