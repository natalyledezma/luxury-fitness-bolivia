#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace emoji indicators on piece buttons with text labels below each button."""

with open(r'c:\Users\PC\Desktop\antigravity\proyectolandingnat\index.html', 'rb') as f:
    raw = f.read()

text = raw.replace(b'\r\n', b'\n').replace(b'\r', b'\n').decode('utf-8')

# ── 1. Replace actualizarBotonesPieza  ────────────────────────────────────────
# Remove emoji; clear the text label (no talla context here).

OLD_ACTUALIZAR_PIEZA = """    function actualizarBotonesPieza(card, datos) {
      const tallas = ['P', 'M', 'L', 'XL'];
      card.querySelectorAll('.pieza-btn').forEach(pbtn => {
        const nombre = (pbtn.firstChild && pbtn.firstChild.nodeType === 3 ? pbtn.firstChild.textContent.trim() : pbtn.textContent.trim());
        const prefix = nombre === 'Top' ? 'Top' : 'Bot';
        const stockMap = buildStockMap(datos, prefix);
        const conInfo = tallas.filter(t => stockMap[t] !== null);
        const totalStock = conInfo.reduce((sum, t) => sum + (stockMap[t] || 0), 0);
        const pocoStock = conInfo.some(t => stockMap[t] !== null && stockMap[t] > 0 && stockMap[t] <= 3);
        const ind = pbtn.querySelector('.pieza-ind');
        if (ind) ind.remove();
        pbtn.disabled = false;
        pbtn.classList.remove('soldout', 'selected');
        if (conInfo.length > 0 && totalStock === 0) {
          pbtn.disabled = true;
          pbtn.classList.add('soldout');
          const i = document.createElement('span');
          i.className = 'pieza-ind';
          i.textContent = ' \U0001f534';
          pbtn.appendChild(i);
        } else if (pocoStock) {
          const i = document.createElement('span');
          i.className = 'pieza-ind';
          i.textContent = ' \U0001f7e1';
          pbtn.appendChild(i);
        }
      });
    }"""

NEW_ACTUALIZAR_PIEZA = """    function actualizarBotonesPieza(card, datos) {
      const tallas = ['P', 'M', 'L', 'XL'];
      card.querySelectorAll('.pieza-btn').forEach(pbtn => {
        const nombre = (pbtn.firstChild && pbtn.firstChild.nodeType === 3 ? pbtn.firstChild.textContent.trim() : pbtn.textContent.trim());
        const prefix = nombre === 'Top' ? 'Top' : 'Bot';
        const stockMap = buildStockMap(datos, prefix);
        const conInfo = tallas.filter(t => stockMap[t] !== null);
        const totalStock = conInfo.reduce((sum, t) => sum + (stockMap[t] || 0), 0);
        pbtn.disabled = false;
        pbtn.classList.remove('soldout', 'selected');
        if (conInfo.length > 0 && totalStock === 0) {
          pbtn.disabled = true;
          pbtn.classList.add('soldout');
        }
        // No talla selected — clear label
        const lbl = pbtn.closest('.pieza-item') && pbtn.closest('.pieza-item').querySelector('.pieza-stock-lbl');
        if (lbl) { lbl.textContent = ''; lbl.style.color = ''; }
      });
    }"""

assert OLD_ACTUALIZAR_PIEZA in text, "actualizarBotonesPieza not found"
text = text.replace(OLD_ACTUALIZAR_PIEZA, NEW_ACTUALIZAR_PIEZA, 1)
print("1. actualizarBotonesPieza updated")

# ── 2. Replace actualizarBotonesPiezaPorTalla  ────────────────────────────────
# Remove emoji; write text label below each button.

OLD_POR_TALLA = """    function actualizarBotonesPiezaPorTalla(card, datos, talla) {
      card.querySelectorAll('.pieza-btn').forEach(pbtn => {
        const nombre = (pbtn.firstChild && pbtn.firstChild.nodeType === 3 ? pbtn.firstChild.textContent.trim() : pbtn.textContent.trim());
        const prefix = nombre === 'Top' ? 'Top' : 'Bot';
        const stock = getStockPieza(datos, prefix, talla);
        const ind = pbtn.querySelector('.pieza-ind');
        if (ind) ind.remove();
        pbtn.disabled = false;
        pbtn.classList.remove('soldout');
        if (stock === 0) {
          pbtn.disabled = true;
          pbtn.classList.add('soldout');
          if (pbtn.classList.contains('selected')) pbtn.classList.remove('selected');
          const i = document.createElement('span');
          i.className = 'pieza-ind';
          i.textContent = ' \U0001f534';
          pbtn.appendChild(i);
        } else if (stock !== null && stock <= 3) {
          const i = document.createElement('span');
          i.className = 'pieza-ind';
          i.textContent = ' \U0001f7e1';
          pbtn.appendChild(i);
        }
      });
    }"""

NEW_POR_TALLA = """    function actualizarBotonesPiezaPorTalla(card, datos, talla) {
      card.querySelectorAll('.pieza-btn').forEach(pbtn => {
        const nombre = (pbtn.firstChild && pbtn.firstChild.nodeType === 3 ? pbtn.firstChild.textContent.trim() : pbtn.textContent.trim());
        const prefix = nombre === 'Top' ? 'Top' : 'Bot';
        const stock = getStockPieza(datos, prefix, talla);
        pbtn.disabled = false;
        pbtn.classList.remove('soldout');
        const lbl = pbtn.closest('.pieza-item') && pbtn.closest('.pieza-item').querySelector('.pieza-stock-lbl');
        if (stock === 0) {
          pbtn.disabled = true;
          pbtn.classList.add('soldout');
          if (pbtn.classList.contains('selected')) pbtn.classList.remove('selected');
          if (lbl) { lbl.textContent = 'agotado'; lbl.style.color = '#ef4444'; }
        } else if (stock !== null && stock <= 3) {
          if (lbl) { lbl.textContent = 'pocas unidades'; lbl.style.color = '#f59e0b'; }
        } else {
          if (lbl) { lbl.textContent = ''; lbl.style.color = ''; }
        }
      });
    }"""

assert OLD_POR_TALLA in text, "actualizarBotonesPiezaPorTalla not found"
text = text.replace(OLD_POR_TALLA, NEW_POR_TALLA, 1)
print("2. actualizarBotonesPiezaPorTalla updated")

# ── 3. Update seleccionarPieza — clear labels when piece is chosen (talla cleared) ──

OLD_SEL_PIEZA = """    function seleccionarPieza(btn) {
      const card = btn.closest('.product-card');
      card.querySelectorAll('.pieza-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
      const datos = _ultimoInventario[card.dataset.code];
      if (datos) {
        const nombre = (btn.firstChild && btn.firstChild.nodeType === 3 ? btn.firstChild.textContent.trim() : btn.textContent.trim());
        const prefix = nombre === 'Top' ? 'Top' : 'Bot';
        actualizarTallas(card, buildStockMap(datos, prefix));
      }
    }"""

NEW_SEL_PIEZA = """    function seleccionarPieza(btn) {
      const card = btn.closest('.product-card');
      card.querySelectorAll('.pieza-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      card.querySelectorAll('.talla-btn').forEach(b => b.classList.remove('selected'));
      const msg = card.querySelector('.val-msg');
      if (msg) msg.remove();
      // Talla was cleared — hide stock labels until talla is re-selected
      card.querySelectorAll('.pieza-stock-lbl').forEach(lbl => { lbl.textContent = ''; lbl.style.color = ''; });
      const datos = _ultimoInventario[card.dataset.code];
      if (datos) {
        const nombre = (btn.firstChild && btn.firstChild.nodeType === 3 ? btn.firstChild.textContent.trim() : btn.textContent.trim());
        const prefix = nombre === 'Top' ? 'Top' : 'Bot';
        actualizarTallas(card, buildStockMap(datos, prefix));
      }
    }"""

assert OLD_SEL_PIEZA in text, "seleccionarPieza not found"
text = text.replace(OLD_SEL_PIEZA, NEW_SEL_PIEZA, 1)
print("3. seleccionarPieza updated")

# ── 4. Update init — wrap each piece button in pieza-item div with label below ──

OLD_INIT_BTN = """        piezas.forEach(p => {
          const pbtn = document.createElement('button');
          pbtn.className = 'pieza-btn text-[10px] font-semibold border border-gray-200 rounded-md px-2.5 py-1 hover:bg-black hover:text-white hover:border-black transition-colors';
          pbtn.textContent = p.nombre;
          pbtn.dataset.precio = p.precio;
          pbtn.addEventListener('click', () => seleccionarPieza(pbtn));
          piezaRow.appendChild(pbtn);
        });"""

NEW_INIT_BTN = """        piezas.forEach(p => {
          const piezaItem = document.createElement('div');
          piezaItem.className = 'pieza-item flex flex-col items-center';
          const pbtn = document.createElement('button');
          pbtn.className = 'pieza-btn text-[10px] font-semibold border border-gray-200 rounded-md px-2.5 py-1 hover:bg-black hover:text-white hover:border-black transition-colors';
          pbtn.textContent = p.nombre;
          pbtn.dataset.precio = p.precio;
          pbtn.addEventListener('click', () => seleccionarPieza(pbtn));
          const stockLbl = document.createElement('span');
          stockLbl.className = 'pieza-stock-lbl text-[8px] font-bold text-center leading-none mt-0.5';
          piezaItem.appendChild(pbtn);
          piezaItem.appendChild(stockLbl);
          piezaRow.appendChild(piezaItem);
        });"""

assert OLD_INIT_BTN in text, "init piece button creation not found"
text = text.replace(OLD_INIT_BTN, NEW_INIT_BTN, 1)
print("4. init piece button creation updated")

with open(r'c:\Users\PC\Desktop\antigravity\proyectolandingnat\index.html', 'wb') as f:
    f.write(text.replace('\n', '\r\n').encode('utf-8'))

print("\nAll done. File written successfully.")
