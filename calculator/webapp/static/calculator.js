function getCookie(name) {
  let value = null;
  document.cookie.split(';').forEach(c => {
    c = c.trim();
    if (c.startsWith(name + '=')) value = decodeURIComponent(c.substring(name.length + 1));
  });
  return value;
}

const csrftoken = getCookie('csrftoken');

document.querySelectorAll('button').forEach(btn => btn.onclick = async () => {
  const A = +document.getElementById('numA').value;
  const B = +document.getElementById('numB').value;
  const res = document.getElementById('result');
  try {
    const r = await fetch(btn.dataset.url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrftoken },
      body: JSON.stringify({ A, B })
    });
    const d = await r.json();
    res.textContent = r.ok ? 'Результат: ' + d.answer : 'Ошибка: ' + d.error;
    res.className = r.ok ? 'success' : 'error';
  } catch(e) {
    res.textContent = 'Ошибка: ' + e.message;
    res.className = 'error';
  }
});





