# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-merge
%global full_version 0.23.0
%global pkgname gix-merge-0.23

Name:           rust-gix-merge-0.23
Version:        0.23.0
Release:        %autorelease
Summary:        Rust crate "gix-merge"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:0cf6d8a0724d529adb7f4b1db8cb8408b829298a1e5f7ea167be4e36d113059b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1) >= 1.12.0
Requires:       crate(gix-command-0.12/default) >= 0.12.1
Requires:       crate(gix-diff-0.70/blob) >= 0.70.0
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-filter-0.36/default) >= 0.36.1
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-imara-diff-0.3/default) >= 0.3.2
Requires:       crate(gix-index-0.58/default) >= 0.58.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-quote-0.10/default) >= 0.10.1
Requires:       crate(gix-revision-0.52/merge-base) >= 0.52.0
Requires:       crate(gix-revwalk-0.38/default) >= 0.38.0
Requires:       crate(gix-tempfile-26/default) >= 26.0.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-worktree-0.59/attributes) >= 0.59.0
Requires:       crate(nonempty-0.12/default) >= 0.12.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-merge"

%package     -n %{name}+document-features
Summary:        The gitoxide project implementing merge algorithms - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-merge crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        The gitoxide project implementing merge algorithms - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(gix-object-0.66/serde) >= 0.66.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-merge crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project implementing merge algorithms - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-merge crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project implementing merge algorithms - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-merge crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
