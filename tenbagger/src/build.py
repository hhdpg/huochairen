"""《十倍》 story: 60s B6 Studio 62 native shots built by code.

Track names in the authored acts are local (e.g. 'hand'); B6 tracks are global,
so ScopeStage renames each track uniquely and rewrites '@name' references.
"""

from stage import Stage
from acts import act1, act2, act3, act4, act5

D = 60.0


class ScopeStage(Stage):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self._epoch = 0
        self._alias = {}

    def track(self, name, x):
        uniq = f"{name}__{self._epoch}"
        self._alias[name] = uniq
        return super().track(uniq, x)

    def clear(self):
        super().clear()
        self._epoch += 1
        self._alias = {}

    def _fix(self, v):
        if isinstance(v, str) and v.startswith('@'):
            return '@' + self._alias.get(v[1:], v[1:])
        if isinstance(v, list):
            return [self._fix(i) for i in v]
        if isinstance(v, dict):
            return {k: self._fix(i) for k, i in v.items()}
        return v

    def add(self, **a):
        return super().add(**self._fix(a))


def build():
    s = ScopeStage('garden', D, primary='9:16')
    act1(s)
    act2(s)
    act3(s)
    act4(s)
    act5(s)
    s.write('/Users/xie_cd/workproject/huochairen/tenbagger/project')
    return s


if __name__ == '__main__':
    build()
