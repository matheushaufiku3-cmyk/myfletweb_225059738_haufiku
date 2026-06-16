import flet as ft
import os
import subprocess
import shutil

def main(page: ft.Page):
    page.title = "My Portfolio Dashboard"
    page.padding = 30
    page.scroll = ft.ScrollMode.AUTO
    
    # Safe Background Setup using basic hex color strings
    page.bgcolor = "#f8fafc"
    try:
        page.decoration = ft.BoxDecoration(
            image=ft.DecorationImage(
                src="A.jpg",
                fit="cover",
                opacity=0.15 
            )
        )
    except:
        pass

    # --- ADVANCED LOCAL VIDEO LAUNCHER (With VLC Integration) ---
    def play_video(video_name):
        video_path = os.path.abspath(os.path.join("assets", video_name))
        
        # Check if the video actually exists locally
        if not os.path.exists(video_path):
            print(f"Error: Video file not found at {video_path}")
            return

        # 1. Try to find VLC in common installation paths
        vlc_path = None
        
        # Check if VLC is in the system PATH environment variable
        vlc_lookup = shutil.which("vlc")
        if vlc_lookup:
            vlc_path = vlc_lookup
        else:
            # Common hardcoded installation paths if not in PATH
            possible_vlc_paths = [
                r"C:\Program Files\VideoLAN\VLC\vlc.exe",         # Windows 64-bit
                r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe",   # Windows 32-bit
                "/Applications/VLC.app/Contents/MacOS/VLC",       # macOS
                "/usr/bin/vlc",                                   # Linux
            ]
            for path in possible_vlc_paths:
                if os.path.exists(path):
                    vlc_path = path
                    break

        # 2. Execution Strategy
        try:
            if vlc_path:
                # Launch via VLC explicitly
                subprocess.Popen([vlc_path, video_path])
            else:
                # Fallback to system default player if VLC isn't installed
                if hasattr(os, 'startfile'):
                    os.startfile(video_path)  # Windows Native
                else:
                    subprocess.Popen(['open', video_path])  # macOS / Linux Native
        except Exception as e:
            print(f"Failed to play video: {e}")

    # --- DEFINING THE CONTENT VIEWS ---

    # 1. About View
    about_view = ft.Column(
        controls=[
            ft.Text("About Me", size=32, weight=ft.FontWeight.BOLD, color="#1e3a8a"),
            ft.Text("Welcome to my academic portfolio. Below are my profile pictures.", size=16, color="#334155"),
            ft.ResponsiveRow(
                controls=[
                    ft.Container(ft.Image(src="picture1.jpg", fit="contain"), col={"sm": 12, "md": 4}),
                    ft.Container(ft.Image(src="picture2.jpg", fit="contain"), col={"sm": 12, "md": 4}),
                    ft.Container(ft.Image(src="picture3.jpg", fit="contain"), col={"sm": 12, "md": 4}),
                ],
                run_spacing=20
            )
        ],
        spacing=20,
        visible=True 
    )

    # 2. MATLAB View
    matlab_view = ft.Column(
        controls=[
            ft.Text("MATLAB Course Certificates", size=32, weight=ft.FontWeight.BOLD, color="#1e3a8a"),
            ft.ResponsiveRow(
                controls=[
                    ft.Container(ft.Image(src="cert1.jpg", fit="contain"), col={"sm": 12, "md": 6}),
                    ft.Container(ft.Image(src="cert2.jpg", fit="contain"), col={"sm": 12, "md": 6}),
                    ft.Container(ft.Image(src="cert3.jpg", fit="contain"), col={"sm": 12, "md": 6}),
                    ft.Container(ft.Image(src="cert4.jpg", fit="contain"), col={"sm": 12, "md": 6}),
                ],
                run_spacing=20
            )
        ],
        spacing=20,
        visible=False
    )

    # 3. Project Contribution View
    project_view = ft.Column(
        controls=[
            ft.Text("Project Contribution Proof", size=32, weight=ft.FontWeight.BOLD, color="#1e3a8a"),
            
            ft.TextField(
                label="Contribution Description", 
                multiline=True, 
                min_lines=3,
                read_only=True,
                value="Leveraged Firebase to build and scale backend services, implementing Cloud Firestore for real-time data sync and Cloud Functions for serverless logic. Integrated secure authentication and managed asset storage, significantly optimizing application performance and reducing infrastructure overhead."
            
            ),
            
            ft.Text("Project Demonstration Video:", size=18, weight=ft.FontWeight.W_600, color="#11030E01"),
            
            # Interactive Media Box
            ft.Container(
                content=ft.Column([
                    ft.Text("📺 Video Content: vid1.mp4", size=18, weight=ft.FontWeight.BOLD, color="white"),
                    ft.Text("Click this block to play the presentation video file directly in VLC or your system player.", size=14, color="white70"),
                ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor="#0564E9",
                padding=30,
                border_radius=12,
                on_click=lambda _: play_video("vid1.mp4")
            ),
            
            ft.Text("Visual Contribution Evidence:", size=18, weight=ft.FontWeight.W_600, color="#55333A"),
            ft.Container(
                content=ft.Image(src="4.jpg", fit="contain")
            )
        ],
        spacing=20,
        visible=False
    )

    # 4. Coursework View
    coursework_view = ft.Column(
        controls=[
            ft.Text("Coursework Overview", size=32, weight=ft.FontWeight.BOLD, color="#1e3a8a"),
            
            ft.Text("Coursework Documentation Image:", size=18, weight=ft.FontWeight.W_600, color="#334155"),
            ft.Container(
                content=ft.Image(src="AB.jpg", fit="contain")
            ),
            
            ft.Text("Coursework Practical Presentation Video:", size=18, weight=ft.FontWeight.W_600, color="#334155"),
            
            # Interactive Media Box
            ft.Container(
                content=ft.Column([
                    ft.Text("📺 Video Content: vid2.mp4", size=18, weight=ft.FontWeight.BOLD, color="white"),
                    ft.Text("Click this block to play the coursework presentation file directly in VLC or your system player.", size=14, color="white70"),
                ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor="#334155",
                padding=30,
                border_radius=12,
                on_click=lambda _: play_video("vid2.mp4")
            )
        ],
        spacing=20,
        visible=False
    )

    # Main structure assembly
    main_content = ft.Container(
        content=ft.Column([about_view, matlab_view, project_view, coursework_view]),
        padding=10
    )

    # Switching logic engine
    def navigate_to(target_view, title_text):
        about_view.visible = False
        matlab_view.visible = False
        project_view.visible = False
        coursework_view.visible = False
        
        target_view.visible = True
        app_bar.title.value = title_text
        page.update()

    # App bar setup
    app_bar = ft.AppBar(
        title=ft.Text("Home - About", size=22, weight=ft.FontWeight.BOLD, color="white"),
        bgcolor="#1e293b",
        center_title=True,
        actions=[
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(content=ft.Text("About"), on_click=lambda _: navigate_to(about_view, "Home - About")),
                    ft.PopupMenuItem(content=ft.Text("MATLAB Course"), on_click=lambda _: navigate_to(matlab_view, "MATLAB Course")),
                    ft.PopupMenuItem(content=ft.Text("Project Contribution"), on_click=lambda _: navigate_to(project_view, "Project Contributions")),
                    ft.PopupMenuItem(content=ft.Text("Coursework"), on_click=lambda _: navigate_to(coursework_view, "Coursework")),
                ]
            )
        ]
    )

    page.appbar = app_bar
    page.add(main_content)

if __name__ == "__main__":
    ft.app(target=main, assets_dir="assets")