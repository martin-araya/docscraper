class Docscraper < Formula
  desc "Turn documentation sites into Markdown, from a terminal app"
  homepage "https://github.com/martin-araya/docscraper"
  url "https://github.com/martin-araya/docscraper/archive/refs/tags/v0.1.1.tar.gz"
  sha256 "fc5552c223a078670ff2232cf6f633fbfcb46ab7a318ff017badc6918f965c32"
  license "PolyForm-Noncommercial-1.0.0"
  head "https://github.com/martin-araya/docscraper.git", branch: "dev"

  depends_on "uv" => :build
  depends_on "python@3.12"

  # The prebuilt wheels have no room in their headers for longer paths.
  preserve_rpath

  def install
    # Exactly the versions of uv.lock, in an environment of its own.
    ENV["UV_PROJECT_ENVIRONMENT"] = libexec
    ENV["UV_PYTHON"] = formula_opt_bin("python@3.12")/"python3.12"
    ENV["UV_PYTHON_DOWNLOADS"] = "never"
    ENV["UV_LINK_MODE"] = "copy"
    ENV["UV_CACHE_DIR"] = buildpath/".uv-cache"
    cd "backend" do
      system "uv", "sync", "--frozen", "--no-dev", "--no-editable"
    end
    bin.install_symlink libexec/"bin/docscraper", libexec/"bin/docscrapper"
  end

  def caveats
    <<~EOS
      Abre la app con:
        docscraper init

      Fuera de un proyecto docscraper guarda todo en ~/docscraper.
      Los sitios con JavaScript necesitan un navegador: Sistema > Instalar navegador.
    EOS
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/docscraper --version") unless build.head?
    assert_match "output_dir", shell_output("#{bin}/docscraper paths --json")
    assert_path_exists libexec/"sites/uv.yaml"
  end
end
