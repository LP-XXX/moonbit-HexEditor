///|
fn search_summary(count : Int32) -> String {
  let catalog = if @env.get_env_var("HEXEDITOR_LANG") == Some("zh") {
    try! @moonmo.Catalog::from_bytes(search_zh_mo)
  } else {
    @moonmo.Catalog::empty()
  }
  catalog
  .ngettext("Found %d match:", "Found %d matches:", count.to_uint64())
  .replace_all(old="%d", new=count.to_string())
}
