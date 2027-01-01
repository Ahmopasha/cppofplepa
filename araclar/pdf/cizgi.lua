-- Ayırıcı çizgiyi, sayfa başına düşünce kaybolan biçimiyle basar (yalnızca PDF);
-- bkz. baslik.tex, \ayiricicizgi.
function HorizontalRule()
  return pandoc.RawBlock("latex", "\\ayiricicizgi")
end
