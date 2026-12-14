-- Remove Quarto's empty marker so the GFM writer emits a Markdown link.
function Link(link)
  if link.attributes["project-resolve-ignore"] == "" then
    link.attributes["project-resolve-ignore"] = nil
    return link
  end
end
