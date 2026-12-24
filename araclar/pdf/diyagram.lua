-- Diyagramı, derle.py'nin SVG'den ürettiği TikZ çizimiyle değiştirir (yalnızca PDF).
-- Alternatif metin PDF'e basılmaz; şekli tanıtan cümle bölümün kendi metnindedir.
function Figure(sekil)
  local hedef
  sekil:walk({ Image = function(resim) hedef = resim.src end })
  local ad = hedef and hedef:match("^(diyagramlar/.+)%.svg$")
  if not ad then return nil end
  local dosya = assert(io.open(ad .. ".tex", "r"))
  local tikz = dosya:read("a")
  dosya:close()
  return pandoc.RawBlock("latex", "\\begin{diyagram}\n" .. tikz .. "\\end{diyagram}")
end
