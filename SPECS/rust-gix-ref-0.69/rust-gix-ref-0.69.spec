# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-ref
%global full_version 0.69.1
%global pkgname gix-ref-0.69

Name:           rust-gix-ref-0.69
Version:        0.69.1
Release:        %autorelease
Summary:        Rust crate "gix-ref"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:68686e4697b9cd15d1b152ef51df870513210ed22938eacc13b3672b76035f13
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(gix-actor-0.44/default) >= 0.44.1
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-fs-0.24/default) >= 0.24.1
Requires:       crate(gix-fs-0.24/walkdir) >= 0.24.1
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-lock-26/default) >= 26.0.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-parallel-0.50/default) >= 0.50.0
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-tempfile-26) >= 26.0.0
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-validate-0.13/default) >= 0.13.1
Requires:       crate(memmap2-0.9/default) >= 0.9.11

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-ref"

%package     -n %{name}+document-features
Summary:        Handle git references - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.1
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Handle git references - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-actor-0.44/serde) >= 0.44.1
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(gix-object-0.66/serde) >= 0.66.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        Handle git references - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        Handle git references - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-ref crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
