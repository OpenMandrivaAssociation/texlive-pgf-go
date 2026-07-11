%global tl_name pgf-go
%global tl_revision 78101

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2025.03.10
Release:	%{tl_revision}.1
Summary:	Diagramming and commenting on Go games
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/pgf-go
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pgf-go.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pgf-go.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
A LaTeX package for creating Go (Baduk) diagrams with ease. It features
an efficient coordinate-loading syntax to streamline workflows and
offers flexible profile manipulation, allowing users to customize board
layouts, stones, and annotations effortlessly.

