import os
import http.server
import socketserver
from pathlib import Path
from livereload import Server

class PreviewServer:
    def __init__(self, site_dir='site', port=8000):
        self.site_dir = Path(site_dir)
        self.port = port

    def serve(self, generator_callback, input_dir):
        """
        Serve the static site with live reload.
        generator_callback: function to rebuild the site
        input_dir: directory to watch for changes
        """
        if not self.site_dir.exists():
            print(f"Output directory {self.site_dir} not found. Building first...")
            generator_callback()

        server = Server()
        
        # Watch input directory for changes and trigger rebuild
        server.watch(str(input_dir), generator_callback)
        
        # Watch templates and static files too
        server.watch('generator/templates/', generator_callback)
        server.watch('generator/static/', generator_callback)
        server.watch('config.yaml', generator_callback)

        print(f"\n🚀 Preview server starting at http://localhost:{self.port}")
        print(f"👀 Watching for changes in: {input_dir}")
        server.serve(port=self.port, root=str(self.site_dir))
