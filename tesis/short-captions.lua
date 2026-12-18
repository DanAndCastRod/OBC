--- short-captions.lua
--- 1. En LaTeX/PDF: mueve el atributo short-caption="..." de cada imagen al
---    slot nativo ShortCaption de la figura (AST de Pandoc 3), de modo que el
---    writer LaTeX emita \caption[corto]{largo} para \listoffigures.
--- 2. En DOCX: pandoc-crossref construye la Lista de Figuras como un OrderedList
---    usando el caption largo; este filtro sustituye cada entrada de esa lista
---    por su short-caption correspondiente para mantener el índice limpio.

local short_list = {}

function Figure(fig)
  local short = nil
  fig.content:walk({
    Image = function(img)
      if img.attributes['short-caption'] then
        short = img.attributes['short-caption']
      end
    end
  })
  if short then
    local doc = pandoc.read(short, 'markdown')
    local inlines = pandoc.utils.blocks_to_inlines(doc.blocks)
    table.insert(short_list, inlines)
    fig.caption.short = inlines
    return fig
  else
    table.insert(short_list, false)
  end
end

function Pandoc(doc)
  if FORMAT ~= 'docx' or #short_list == 0 then
    return nil
  end
  local blocks = doc.blocks
  local after_lof_header = false
  for i = 1, #blocks do
    local b = blocks[i]
    if b.t == 'Header' then
      local txt = pandoc.utils.stringify(b)
      after_lof_header = (txt == 'Lista de Figuras' or txt == 'List of Figures')
    elseif after_lof_header and b.t == 'OrderedList' then
      for idx, item in ipairs(b.content) do
        if short_list[idx] then
          b.content[idx] = { pandoc.Plain(short_list[idx]) }
        end
      end
      after_lof_header = false
    end
  end
  return doc
end
