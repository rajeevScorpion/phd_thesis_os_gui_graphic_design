-- Keep internal evidence and gap markers in the source, but not in exports.
function RawBlock(block)
  if block.format:match("html") and block.text:match("^%s*<!%-%-") then
    if block.text:match("claims:%s*CLM%-") or block.text:match("%[GAP:") then
      return {}
    end
  end
end
