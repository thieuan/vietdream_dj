(function () {
  const bookEl = document.getElementById('book');
  const pages = bookEl ? bookEl.querySelectorAll('.page') : [];
  const totalPages = pages.length;

  const isPrintMode = new URLSearchParams(window.location.search).has('print');
  if (isPrintMode || !bookEl || !totalPages) return;

  const prevBtns = [document.getElementById('sidePrev'), document.getElementById('ctrlPrev')];
  const nextBtns = [document.getElementById('sideNext'), document.getElementById('ctrlNext')];
  const firstBtn = document.getElementById('ctrlFirst');
  const lastBtn = document.getElementById('ctrlLast');
  const indicator = document.getElementById('pageIndicator');
  const tocBtn = document.getElementById('tocBtn');
  const tocCtrlBtn = document.getElementById('tocCtrlBtn');
  const tocBackdrop = document.getElementById('tocBackdrop');
  const tocClose = document.getElementById('tocClose');
  const tocItems = document.querySelectorAll('.toc-item');
  const fsBtn = document.getElementById('fsBtn');
  const printBtn = document.getElementById('printBtn');

  function formatNum(n) {
    return String(n).padStart(2, '0');
  }

  let flip = null;
  let lastScale = 0;
  let lastViewportW = window.innerWidth;

  function updateUI(index) {
    const isPortrait = flip ? flip.getOrientation() === 'portrait' : window.innerWidth < 768;

    let label = '';
    if (isPortrait || index === 0 || index >= totalPages - 1) {
      label = `${formatNum(index + 1)} / ${formatNum(totalPages)}`;
    } else {
      const right = Math.min(index + 2, totalPages);
      label = `${formatNum(index + 1)}–${formatNum(right)} / ${formatNum(totalPages)}`;
    }
    if (indicator) indicator.textContent = label;

    const atStart = index <= 0;
    const atEnd = index >= totalPages - 1;
    prevBtns.forEach(b => { if (b) b.disabled = atStart; });
    nextBtns.forEach(b => { if (b) b.disabled = atEnd; });
    if (firstBtn) firstBtn.disabled = atStart;
    if (lastBtn) lastBtn.disabled = atEnd;

    tocItems.forEach(item => {
      const p = Number(item.dataset.page);
      item.classList.toggle('active', p === index || (!isPortrait && index > 0 && p === index + 1));
    });
  }

  function applyScale(force) {
    if (!flip) return;
    const r = flip.getBoundsRect();
    if (!r || !r.pageWidth) return;
    const nextScale = Number((r.pageWidth / 794).toFixed(4));
    // Skip redundant --s writes that trigger full-book repaints on mobile
    if (force || Math.abs(nextScale - lastScale) > 0.002) {
      lastScale = nextScale;
      bookEl.style.setProperty('--s', String(nextScale));
    }
  }

  // Pre-decode images in the background so pages don't blink white mid-flip
  function warmImages() {
    const imgs = bookEl.querySelectorAll('img');
    imgs.forEach(img => {
      if (img.decode && img.complete) {
        img.decode().catch(() => {});
      }
    });
  }

  function initFlip() {
    if (!window.St || !window.St.PageFlip) return;

    const isMobile = window.innerWidth < 820;
    flip = new St.PageFlip(bookEl, {
      width: 794,
      height: 1123,
      size: 'stretch',
      minWidth: 260,
      maxWidth: isMobile ? 640 : 794,
      minHeight: 368,
      maxHeight: isMobile ? 905 : 1123,
      showCover: true,
      usePortrait: true,
      autoSize: true,
      drawShadow: !isMobile,
      maxShadowOpacity: isMobile ? 0 : 0.35,
      mobileScrollSupport: false,
      flippingTime: isMobile ? 420 : 600,
    });

    flip.loadFromHTML(pages);

    flip.on('flip', e => {
      updateUI(e.data);
    });

    flip.on('changeOrientation', () => {
      requestAnimationFrame(() => {
        applyScale(true);
        updateUI(flip.getCurrentPageIndex());
      });
    });

    requestAnimationFrame(() => {
      applyScale(true);
      updateUI(0);
      warmImages();
    });

    // Resize debounce — ignore mobile address-bar height jitter
    let rt = null;
    window.addEventListener('resize', () => {
      const w = window.innerWidth;
      if (w === lastViewportW && isMobile) return;
      lastViewportW = w;
      clearTimeout(rt);
      rt = setTimeout(() => {
        applyScale(false);
        updateUI(flip ? flip.getCurrentPageIndex() : 0);
      }, 120);
    });
  }

  function goPrev() { if (flip) flip.flipPrev(); }
  function goNext() { if (flip) flip.flipNext(); }
  function goTo(index) {
    if (!flip) return;
    const clamped = Math.max(0, Math.min(totalPages - 1, index));
    flip.flip(clamped);
    closeToc();
  }

  prevBtns.forEach(b => { if (b) b.addEventListener('click', goPrev); });
  nextBtns.forEach(b => { if (b) b.addEventListener('click', goNext); });
  if (firstBtn) firstBtn.addEventListener('click', () => goTo(0));
  if (lastBtn) lastBtn.addEventListener('click', () => goTo(totalPages - 1));

  // Table of Contents modal
  function openToc() {
    if (!tocBackdrop) return;
    tocBackdrop.classList.add('open');
    tocBackdrop.setAttribute('aria-hidden', 'false');
    if (tocClose) tocClose.focus();
  }

  function closeToc() {
    if (!tocBackdrop) return;
    tocBackdrop.classList.remove('open');
    tocBackdrop.setAttribute('aria-hidden', 'true');
  }

  if (tocBtn) tocBtn.addEventListener('click', openToc);
  if (tocCtrlBtn) tocCtrlBtn.addEventListener('click', openToc);
  if (tocClose) tocClose.addEventListener('click', closeToc);
  if (tocBackdrop) {
    tocBackdrop.addEventListener('click', e => {
      if (e.target === tocBackdrop) closeToc();
    });
  }
  tocItems.forEach(item => {
    item.addEventListener('click', () => goTo(Number(item.dataset.page)));
  });

  // Fullscreen
  if (fsBtn) {
    fsBtn.addEventListener('click', () => {
      if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen?.();
      } else {
        document.exitFullscreen?.();
      }
    });
    document.addEventListener('fullscreenchange', () => {
      const icon = fsBtn.querySelector('i');
      if (icon) {
        icon.className = document.fullscreenElement ? 'fa-solid fa-compress' : 'fa-solid fa-expand';
      }
      requestAnimationFrame(() => applyScale(true));
    });
  }

  // Print / Export PDF
  if (printBtn) {
    printBtn.addEventListener('click', () => {
      window.print();
    });
  }

  // Keyboard navigation
  window.addEventListener('keydown', e => {
    if (e.key === 'Escape') {
      closeToc();
      return;
    }
    if (tocBackdrop && tocBackdrop.classList.contains('open')) return;
    if (e.key === 'ArrowLeft') goPrev();
    if (e.key === 'ArrowRight') goNext();
    if (e.key === 'Home') goTo(0);
    if (e.key === 'End') goTo(totalPages - 1);
  });

  initFlip();
})();
