# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-credentials
%global full_version 0.42.1
%global pkgname gix-credentials-0.42

Name:           rust-gix-credentials-0.42
Version:        0.42.1
Release:        %autorelease
Summary:        Rust crate "gix-credentials"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:8487f709886267337ee39231a5e68f3c6a4e28fd59e056fc9e66e9638941c633
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(gix-command-0.12/default) >= 0.12.1
Requires:       crate(gix-config-value-0.21/default) >= 0.21.1
Requires:       crate(gix-date-0.18/default) >= 0.18.1
Requires:       crate(gix-error-0.5/bstr) >= 0.5.2
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-path-0.14/default) >= 0.14.1
Requires:       crate(gix-prompt-0.19/default) >= 0.19.1
Requires:       crate(gix-quote-0.10/default) >= 0.10.1
Requires:       crate(gix-sec-0.16/default) >= 0.16.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Requires:       crate(gix-url-0.40/default) >= 0.40.1
Requires:       crate(percent-encoding-2/default) >= 2.3.1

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
Requires:       crate(gix-sec-0.16/serde) >= 0.16.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-credentials crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
