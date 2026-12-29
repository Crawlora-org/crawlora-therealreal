require_relative "lib/crawlora/therealreal/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-therealreal"
  spec.version = Crawlora::Therealreal::VERSION
  spec.summary = "The RealReal API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted The RealReal API. Access luxury consignment listings, designer and category catalogs, and filters. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=therealreal-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-therealreal", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-therealreal/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
