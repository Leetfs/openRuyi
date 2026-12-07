# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-submodule
%global full_version 0.36.1
%global pkgname gix-submodule-0.36

Name:           rust-gix-submodule-0.36
Version:        0.36.1
Release:        %autorelease
Summary:        Rust crate "gix-submodule"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:d558a1307b6f3de2a92bd91d0570c53952d4f2329e6860813007508c8ed413dc
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-config-0.62/default) >= 0.62.1
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-pathspec-0.22/default) >= 0.22.1
Requires:       crate(gix-refspec-0.47/default) >= 0.47.1
Requires:       crate(gix-url-0.40/default) >= 0.40.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-submodule"

%package     -n %{name}+sha1
Summary:        The gitoxide project dealing git submodules - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-refspec-0.47/sha1) >= 0.47.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-submodule crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project dealing git submodules - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-refspec-0.47/sha256) >= 0.47.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-submodule crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
