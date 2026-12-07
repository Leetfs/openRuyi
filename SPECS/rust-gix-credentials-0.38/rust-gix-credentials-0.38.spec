# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-credentials
%global full_version 0.38.2
%global pkgname gix-credentials-0.38

Name:           rust-gix-credentials-0.38
Version:        0.38.2
Release:        %autorelease
Summary:        Rust crate "gix-credentials"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:e8a0fcfcd73229d1a9c34e04edd05dbcb80364ec6f3788d24c546de2916671eb
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-command-0.9/default) >= 0.9.1
Requires:       crate(gix-config-value-0.18/default) >= 0.18.1
Requires:       crate(gix-date-0.15/default) >= 0.15.6
Requires:       crate(gix-path-0.12/default) >= 0.12.2
Requires:       crate(gix-prompt-0.15/default) >= 0.15.1
Requires:       crate(gix-sec-0.14/default) >= 0.14.1
Requires:       crate(gix-trace-0.1/default) >= 0.1.20
Requires:       crate(gix-url-0.36/default) >= 0.36.2
Requires:       crate(thiserror-2/default) >= 2.0.18

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-credentials"

%package     -n %{name}+document-features
Summary:        The gitoxide project to interact with git credentials helpers - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.1
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-credentials crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        The gitoxide project to interact with git credentials helpers - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-sec-0.14/serde) >= 0.14.1
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-credentials crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
