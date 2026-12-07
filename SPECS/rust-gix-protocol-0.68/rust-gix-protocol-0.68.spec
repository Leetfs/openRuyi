# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name gix-protocol
%global full_version 0.68.0
%global pkgname gix-protocol-0.68

Name:           rust-gix-protocol-0.68
Version:        0.68.0
Release:        %autorelease
Summary:        Rust crate "gix-protocol"
License:        MIT OR Apache-2.0
URL:            https://github.com/GitoxideLabs/gitoxide
#!RemoteAsset:  sha256:83677ebae6a1a09dc07f2435b5ebe68470dc51afb74052135e98fd7c11f85ba9
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(bstr-1/unicode) >= 1.12.0
Requires:       crate(gix-date-0.18/default) >= 0.18.1
Requires:       crate(gix-error-0.5/default) >= 0.5.2
Requires:       crate(gix-hash-0.28/default) >= 0.28.1
Requires:       crate(gix-macros-0.2/default) >= 0.2.0
Requires:       crate(gix-ref-0.69/default) >= 0.69.1
Requires:       crate(gix-shallow-0.15/default) >= 0.15.1
Requires:       crate(gix-transport-0.62/default) >= 0.62.0
Requires:       crate(gix-utils-0.5/default) >= 0.5.1
Requires:       crate(gix-utils-0.5/progress) >= 0.5.1
Requires:       crate(nonempty-0.12/default) >= 0.12.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "gix-protocol"

%package     -n %{name}+async-client
Summary:        The gitoxide project for implementing git protocols - feature "async-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/fetch) = %{version}
Requires:       crate(%{pkgname}/futures-lite) = %{version}
Requires:       crate(%{pkgname}/handshake) = %{version}
Requires:       crate(async-trait-0.1/default) >= 0.1.51
Requires:       crate(futures-io-0.3/default) >= 0.3.32
Requires:       crate(gix-transport-0.62/async-client) >= 0.62.0
Provides:       crate(%{pkgname}/async-client) = %{version}

%description -n %{name}+async-client
This metapackage enables feature "async-client" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+blocking-client
Summary:        The gitoxide project for implementing git protocols - feature "blocking-client"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/fetch) = %{version}
Requires:       crate(%{pkgname}/handshake) = %{version}
Requires:       crate(gix-transport-0.62/blocking-client) >= 0.62.0
Provides:       crate(%{pkgname}/blocking-client) = %{version}

%description -n %{name}+blocking-client
This metapackage enables feature "blocking-client" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+document-features
Summary:        The gitoxide project for implementing git protocols - feature "document-features"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(document-features-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/document-features) = %{version}

%description -n %{name}+document-features
This metapackage enables feature "document-features" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+fetch
Summary:        The gitoxide project for implementing git protocols - feature "fetch"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-lock-26/default) >= 26.0.0
Requires:       crate(gix-negotiate-0.38/default) >= 0.38.0
Requires:       crate(gix-object-0.66/default) >= 0.66.1
Requires:       crate(gix-refspec-0.47/default) >= 0.47.1
Requires:       crate(gix-revwalk-0.38/default) >= 0.38.0
Requires:       crate(gix-trace-0.3/default) >= 0.3.1
Provides:       crate(%{pkgname}/fetch) = %{version}

%description -n %{name}+fetch
This metapackage enables feature "fetch" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-lite
Summary:        The gitoxide project for implementing git protocols - feature "futures-lite"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-lite-2/default) >= 2.1.0
Provides:       crate(%{pkgname}/futures-lite) = %{version}

%description -n %{name}+futures-lite
This metapackage enables feature "futures-lite" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+handshake
Summary:        The gitoxide project for implementing git protocols - feature "handshake"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-credentials-0.42/default) >= 0.42.1
Provides:       crate(%{pkgname}/handshake) = %{version}

%description -n %{name}+handshake
This metapackage enables feature "handshake" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        The gitoxide project for implementing git protocols - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bstr-1/serde) >= 1.12.0
Requires:       crate(bstr-1/std) >= 1.12.0
Requires:       crate(bstr-1/unicode) >= 1.12.0
Requires:       crate(gix-hash-0.28/serde) >= 0.28.1
Requires:       crate(gix-shallow-0.15/serde) >= 0.15.1
Requires:       crate(gix-transport-0.62/serde) >= 0.62.0
Requires:       crate(serde-1/derive) >= 1.0.114
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha1
Summary:        The gitoxide project for implementing git protocols - feature "sha1"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha1) >= 0.28.1
Provides:       crate(%{pkgname}/sha1) = %{version}

%description -n %{name}+sha1
This metapackage enables feature "sha1" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+sha256
Summary:        The gitoxide project for implementing git protocols - feature "sha256"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(gix-hash-0.28/sha256) >= 0.28.1
Provides:       crate(%{pkgname}/sha256) = %{version}

%description -n %{name}+sha256
This metapackage enables feature "sha256" for the Rust gix-protocol crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
