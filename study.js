// Keep the archive, lessons and chapter lists readable without JavaScript.
(() => {
  const all = (selector, root = document) => [...root.querySelectorAll(selector)];
  const normalize = text => text.toLowerCase().replace(/[’'-]/g, '');
  for (const label of all('.finder')) {
    const root = label.parentElement;
    const groups = all('.module, .year', root);
    const lessons = all('.module li, .post-row', root);
    const input = label.querySelector('input');
    const status = label.querySelector('[role=status]');
    const words = lessons.map(item => normalize([
      item.textContent, item.dataset.keywords || '',
      item.closest('.module')?.querySelector('summary').textContent || ''
    ].join(' ')));
    let previous = null;
    label.hidden = false;
    function filter() {
      const query = normalize(input.value.trim());
      if (query && !previous) previous = groups.map(g => g.open);
      const tokens = query.split(/\s+/);
      let count = 0;
      lessons.forEach((item, i) => {
        item.hidden = !tokens.every(word => words[i].includes(word));
        if (!item.hidden) count++;
      });
      groups.forEach((group, i) => {
        if (group.matches('details')) {
          const n = all('li:not([hidden])', group).length;
          group.hidden = !n;
          if (query || previous) group.open = query ? !!n : previous[i];
          group.querySelector('summary span').textContent = n + (n === 1 ? ' lesson' : ' lessons');
        } else {
          let next = group.nextElementSibling;
          while (next?.matches('.post-row[hidden]')) next = next.nextElementSibling;
          group.hidden = !next?.matches('.post-row');
        }
      });
      if (!query) previous = null;
      status.textContent = !query ? '' : count ? count + (count === 1 ? ' match' : ' matches') : 'No matches. Try a different term.';
    }
    input.addEventListener('input', filter);
    filter();
  }

  const traces = {
    kadane: [[4,-1,2,-7,3,4], [
      [0,0,'Start at 4. The best sum so far is 4.'],
      [0,1,'Keep the prefix. 4 − 1 = 3 beats starting at −1.'],
      [0,2,'Extend to 5. This is the new best.'],
      [0,3,'The best sum ending here is −2. The overall best stays 5.'],
      [4,4,'Restart at 3. Adding the old −2 would give only 1.'],
      [4,5,'Finish at 7. The winning interval is [4, 5].']
    ]],
    binary: [[1,3,3,4,5,6,7,8], [
      [0,7,'Index 3 holds 4. Look to its right for 8.',3],
      [4,7,'Index 5 holds 6. Discard indices through 5.',5],
      [6,7,'Index 6 holds 7. There is one candidate left.',6],
      [7,7,'Index 7 holds the target, 8.',7]
    ]],
    pair: [[1,2,4,7,11], [
      [0,4,'Target 9. The outer values sum to 12. Move the right pointer left.'],
      [0,3,'1 + 7 = 8. Move the left pointer right.'],
      [1,3,'2 + 7 = 9. Return indices 1 and 3.']
    ]],
    lis: [[1,2,4,3], [
      [0,0,'Read 1. The smallest tail for length one is 1.'],
      [0,1,'Read 2. The tails are now [1, 2].'],
      [0,2,'Read 4. A length-three subsequence ends at 4.'],
      [3,3,'Read 3. Replace 4 to get tails [1, 2, 3]. The length stays three.']
    ]]
  };
  for (const box of all('[data-trace]')) {
    const [values, steps] = traces[box.dataset.trace];
    box.innerHTML = '<small>Trace by hand</small><div class="cells"></div><p aria-live="polite"></p><div class="step"><button>← Back</button><span></span><button>Next →</button></div>';
    const [back, next] = all('button', box);
    let index = 0;
    const draw = () => {
      const [l,r,explanation,mid] = steps[index];
      box.querySelector('.cells').innerHTML = values.map((value,i) => {
        const mark = i === mid || i === l || i === r;
        return '<span class="' + (mark ? 'active' : i > l && i < r ? 'inside' : '') + '">' + value + '</span>';
      }).join('');
      box.querySelector('p').textContent = explanation;
      box.querySelector('.step span').textContent = (index+1) + ' / ' + steps.length;
      back.disabled = !index;
      next.textContent = index === steps.length-1 ? 'Replay ↺' : 'Next →';
    };
    back.onclick = () => { index--; draw(); };
    next.onclick = () => { index = (index+1) % steps.length; draw(); };
    draw();
  }

  function button(label, parent) {
    const el = document.createElement('button');
    el.type = 'button';
    el.textContent = label;
    parent.append(el);
    return el;
  }
  for (const block of all('.lesson div.sourceCode')) {
    const bar = document.createElement('div');
    bar.className = 'code-bar';
    bar.textContent = 'C++17';
    block.prepend(bar);
    const copy = button('Copy code', bar);
    copy.onclick = async () => {
      const code = block.querySelector('code');
      try {
        await navigator.clipboard.writeText(code.textContent);
        copy.textContent = 'Copied';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(code);
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        copy.textContent = 'Selected';
      }
      setTimeout(() => { copy.textContent = 'Copy code'; }, 1800);
    };
  }
  if (document.querySelector('.note') && window.HTMLDialogElement) {
    const zoom = document.createElement('dialog');
    zoom.className = 'enlarged';
    zoom.setAttribute('aria-label','Enlarged notebook figure');
    document.body.append(zoom);
    button('Close ×',zoom).onclick = () => zoom.close();
    const img = document.createElement('img');
    img.loading = "lazy";
    zoom.append(img);
    zoom.onclick = e => { if (e.target === zoom) zoom.close(); };
    zoom.onclose = () => zoom.scrollTo(0,0);
    window.addEventListener('hashchange', () => zoom.close());
    for (const figure of all('figure.note')) {
      const original = figure.querySelector('img');
      const show = button('', figure);
      figure.prepend(show);
      show.append(original);
      show.setAttribute('aria-label', 'Enlarge · ' + original.alt);
      show.onclick = () => {
        img.src = original.src;
        img.alt = original.alt;
        zoom.showModal();
      };
    }
  }
})();
