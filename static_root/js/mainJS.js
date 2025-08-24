// آرایه سراسری همه انتخاب‌ها
let selected = [];

// همه مجموعه‌های frameworks رو می‌گیریم
const frameworkLists = document.querySelectorAll(".frameworks");

frameworkLists.forEach((list) => {
  const checkboxes = list.querySelectorAll('input[type="checkbox"]');
  checkboxes.forEach((cb) => {
    cb.addEventListener("change", function () {
      if (this.checked) {
        // اضافه کردن فقط اگر قبلا وجود نداشت
        if (!selected.includes(this.value)) {
          selected.push(this.value);
        }
      } else {
        // حذف
        selected = selected.filter((item) => item !== this.value);
      }
      console.log("همه انتخاب‌ها:", selected);
    });
  });
});

// //////////////////////////////////////////

document.getElementById("jobForm").addEventListener("submit", function (e) {
  let checked = document.querySelector("input[name='job']:checked");
  if (checked) {
    selected.push(checked.value);
  }
  document.getElementById("selectedArray").value = JSON.stringify(selected);
});

// ///////////////////////////////////////////////////////////



document.addEventListener("DOMContentLoaded", function () {
  const toggleBtn = document.querySelector("[data-modal-target='select-modal']");
  const foodList = document.getElementById("food-list");

  toggleBtn.addEventListener("click", function () {
    console.log("Sending selected:", selected);

    fetch("/post_selection/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": getCookie("csrftoken"),
      },
      body: JSON.stringify({ selected: selected }),
    })
    .then((response) => response.json())
    .then((data) => {
      console.log("Server Response:", data);
      // پاک کردن لیست قبلی
      foodList.innerHTML = "";

      if (data.status === "ok" && data.received.length > 0) {
        data.received.forEach((item, idx) => {
          const [foodName, score] = item;

          // ایجاد لیبل و input
          const li = document.createElement("li");
          const input = document.createElement("input");
          input.type = "radio";
          input.name = "food";
          input.id = `food-${idx}`;
          input.value = foodName;
          input.classList.add("hidden", "peer");
          if (idx === 0) input.required = true;

          const label = document.createElement("label");
          label.htmlFor = `food-${idx}`;
          label.className = "inline-flex items-center justify-between w-full p-5 text-gray-900 bg-white border border-gray-200 rounded-lg cursor-pointer dark:hover:text-gray-300 dark:border-gray-500 dark:peer-checked:text-blue-500 peer-checked:border-blue-600 dark:peer-checked:border-blue-600 peer-checked:text-blue-600 hover:text-gray-900 hover:bg-gray-100 dark:text-white dark:bg-gray-600 dark:hover:bg-gray-500";

          label.innerHTML = `
            <div class="block">
              <div class="w-full text-lg font-semibold">${foodName}</div>
            </div>
          `;

          li.appendChild(input);
          li.appendChild(label);
          foodList.appendChild(li);
        });
      } else {
        foodList.innerHTML = `<li class="text-red-500">هیچ غذایی با مواد انتخاب شده پیدا نشد.</li>`;
      }
    })
    .catch((error) => {
      console.error("Error:", error);
    });
  });

  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
      const cookies = document.cookie.split(";");
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === name + "=") {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }
});
 
