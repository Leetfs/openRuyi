# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-fs
%global full_version 0.24.1
%global pkgname gix-fs-0.24

Name:           rust-gix-fs-0.24
Version:        0.24.1
Release:        %autorelease
Summary:        Rust crate "gix-fs"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:808f23d897ddfe847d9b7206bda947901885be623bdf96b226a2dccf87f018c7
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/default) >= 1.12.0
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(libc-0.2/default) >= 0.2.186

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-fs"

%package     -n %{name}+document-features
Summary:        Crate providing file system specific utilities to `gitoxide` - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-fs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Crate providing file system specific utilities to `gitoxide` - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/derive) >= 1.0.114
Requires:       crate(serde-1/std) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-fs crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+walkdir
Summary:        Crate providing file system specific utilities to `gitoxide` - feature "walkdir"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(walkdir-2/default) >= 2.3.2
Provides:       crate(%{pkgname}/walkdir) = %{version}

%description -n %{name}+walkdir
This metapackage enables feature "walkdir" for the Rust gix-fs crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
