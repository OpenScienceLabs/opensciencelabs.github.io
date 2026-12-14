-- Let DoukiMD resolve site URLs from the final page route. Quarto would
-- otherwise make them relative to the temporary source directory.
function Link(link)
  if link.target:sub(1, 1) == "/" then
    link.attributes["project-resolve-ignore"] = "true"
    return link
  end
end
