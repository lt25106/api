// WORK IN PROGRESS

#[macro_use] extern crate rocket;
use rocket::response::content::RawHtml;
use std::sync::OnceLock;

static HTML: OnceLock<String> = OnceLock::new();

#[get("/")]
fn index() -> RawHtml<&'static str> {
  let html = HTML.get_or_init(|| {
    include_str!("../../template.html")
      .replace("__LANGNAME__", "Rust")
      .replace("{{message}}", "Hello")
  });

  RawHtml(html.as_str())
}

#[launch]
fn rocket() -> _ {
  rocket::build().mount("/", routes![index])
}
