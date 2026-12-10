/* 配色切换：自动 / 亮 / 暗
   - 选择存在 localStorage 的 longe-theme 里
   - html[data-theme] 决定实际配色，CSS 里深色规则挂在 html[data-theme="dark"] 上
   - 自动模式下监听系统外观变化 */
(function () {
    var KEY = 'longe-theme';
    var root = document.documentElement;
    var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

    function stored() {
        try { return localStorage.getItem(KEY) || 'auto'; } catch (e) { return 'auto'; }
    }

    function resolve(pref) {
        if (pref === 'light' || pref === 'dark') return pref;
        return mq && mq.matches ? 'dark' : 'light';
    }

    function paint(pref) {
        root.setAttribute('data-theme', resolve(pref));
        root.setAttribute('data-theme-pref', pref);
    }

    paint(stored());

    if (mq) {
        var onChange = function () {
            if (stored() === 'auto') paint('auto');
        };
        if (mq.addEventListener) mq.addEventListener('change', onChange);
        else if (mq.addListener) mq.addListener(onChange);
    }

    function label(pref) {
        if (pref === 'light') return '亮';
        if (pref === 'dark') return '暗';
        return '自动';
    }

    function init() {
        var nav = document.querySelector('.site-nav .sq-wrap > div');
        if (!nav) return;

        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'sq-theme';
        btn.title = '配色：自动 → 亮 → 暗';
        btn.textContent = label(stored());

        btn.addEventListener('click', function () {
            var cur = stored();
            var next = cur === 'auto' ? 'light' : (cur === 'light' ? 'dark' : 'auto');
            try { localStorage.setItem(KEY, next); } catch (e) {}
            paint(next);
            btn.textContent = label(next);
        });

        nav.insertBefore(btn, nav.firstChild);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
})();