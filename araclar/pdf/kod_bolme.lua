-- Metin içindeki uzun kodun satır sonunda bölünebilmesini sağlar (yalnızca PDF).
-- TeX `std::chrono::system_clock::from_time_t` gibi bir adı bölemez ve satır sayfa
-- kenarından taşar. "::", "<", "(", ",", "." ve "_" sonrasına bölünme noktası konur;
-- ceza değeri, başka çare varken buradan bölünmesini önler. Başlıklara dokunulmaz.
local CEZA = pandoc.RawInline("latex", "\\penalty300{}")
local EN_KISA = 12

local function bol(kod)
  if #kod.text < EN_KISA then return nil end
  local parcalar, bas = {}, 1
  local i, n = 1, #kod.text
  while i < n do
    local ikili, harf = kod.text:sub(i, i + 1), kod.text:sub(i, i)
    local son = ikili == "::" and i + 1 or (harf:match("[<(,._]") and i) or nil
    if son and son < n then
      parcalar[#parcalar + 1] = pandoc.Code(kod.text:sub(bas, son))
      parcalar[#parcalar + 1] = CEZA
      bas, i = son + 1, son
    end
    i = i + 1
  end
  if bas == 1 then return nil end
  parcalar[#parcalar + 1] = pandoc.Code(kod.text:sub(bas))
  return parcalar
end

return { {
  traverse = "topdown",
  Header = function(baslik) return baslik, false end,
  Code = function(kod) return bol(kod), false end,
} }
