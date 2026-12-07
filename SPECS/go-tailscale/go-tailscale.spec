# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tailscale
%define go_import_path  tailscale.com
%define tailscale_subdirs %{shrink:
    atomicfile
    client/local
    client/tailscale/apitype
    drive
    envknob
    feature
    feature/buildfeatures
    feature/favorites/pintype
    feature/serviceclientprefs/serviceclient
    health
    hostinfo
    ipn
    ipn/ipnstate
    kube/kubetypes
    metrics
    net/netaddr
    net/netmon
    net/netutil
    net/routecheck
    net/routecheck/peernode
    net/traffic
    net/tsaddr
    net/udprelay/status
    paths
    safesocket
    syncs
    tailcfg
    tailcfg/nodecap
    tailcfg/peercap
    tka
    tsconst
    tstime
    tsweb
    tsweb/varz
    types/appctype
    types/dnstype
    types/empty
    types/ipproto
    types/key
    types/lazy
    types/logger
    types/netmap
    types/opt
    types/persist
    types/preftype
    types/result
    types/structs
    types/tkatype
    types/views
    util/bufiox
    util/cibuild
    util/clientmetric
    util/cloudenv
    util/ctxkey
    util/deephash
    util/dirwalk
    util/dnsname
    util/eventbus
    util/hashx
    util/lineiter
    util/mak
    util/nocasemaps
    util/rands
    util/set
    util/slicesx
    util/syspolicy/internal
    util/syspolicy/pkey
    util/syspolicy/policyclient
    util/syspolicy/ptype
    util/syspolicy/setting
    util/testenv
    util/usermetric
    util/vizerror
    util/winutil
    util/winutil/winenv
    version
    version/distro
    wgengine/filter/filtertype
}

Name:           go-tailscale
Version:        1.104.1
Release:        %autorelease
Summary:        Tailscale client and core Go library packages
License:        BSD-3-Clause
URL:            https://github.com/tailscale/tailscale
#!RemoteAsset:  sha256:bf868b2b1a46b9485d55bcda12c2d7573279ce4474bc6d607f42f1495db36ed8
Source0:        https://github.com/tailscale/tailscale/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n %{_name}-%{version}

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/coder/websocket)
BuildRequires:  go(github.com/fxamacker/cbor/v2)
BuildRequires:  go(github.com/go-json-experiment/json)
BuildRequires:  go(github.com/hdevalence/ed25519consensus)
BuildRequires:  go(github.com/jsimonetti/rtnetlink)
BuildRequires:  go(github.com/mdlayher/netlink)
BuildRequires:  go(github.com/mitchellh/go-ps)
BuildRequires:  go(go4.org/mem)
BuildRequires:  go(go4.org/netipx)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(tailscale.com) = %{version}
Provides:       go(tailscale.com/atomicfile) = %{version}
Provides:       go(tailscale.com/client/local) = %{version}
Provides:       go(tailscale.com/client/tailscale/apitype) = %{version}
Provides:       go(tailscale.com/drive) = %{version}
Provides:       go(tailscale.com/envknob) = %{version}
Provides:       go(tailscale.com/feature) = %{version}
Provides:       go(tailscale.com/feature/buildfeatures) = %{version}
Provides:       go(tailscale.com/feature/favorites/pintype) = %{version}
Provides:       go(tailscale.com/feature/serviceclientprefs/serviceclient) = %{version}
Provides:       go(tailscale.com/health) = %{version}
Provides:       go(tailscale.com/hostinfo) = %{version}
Provides:       go(tailscale.com/ipn) = %{version}
Provides:       go(tailscale.com/ipn/ipnstate) = %{version}
Provides:       go(tailscale.com/kube/kubetypes) = %{version}
Provides:       go(tailscale.com/metrics) = %{version}
Provides:       go(tailscale.com/net/netaddr) = %{version}
Provides:       go(tailscale.com/net/netmon) = %{version}
Provides:       go(tailscale.com/net/netutil) = %{version}
Provides:       go(tailscale.com/net/routecheck) = %{version}
Provides:       go(tailscale.com/net/routecheck/peernode) = %{version}
Provides:       go(tailscale.com/net/traffic) = %{version}
Provides:       go(tailscale.com/net/tsaddr) = %{version}
Provides:       go(tailscale.com/net/udprelay/status) = %{version}
Provides:       go(tailscale.com/paths) = %{version}
Provides:       go(tailscale.com/safesocket) = %{version}
Provides:       go(tailscale.com/syncs) = %{version}
Provides:       go(tailscale.com/tailcfg) = %{version}
Provides:       go(tailscale.com/tailcfg/nodecap) = %{version}
Provides:       go(tailscale.com/tailcfg/peercap) = %{version}
Provides:       go(tailscale.com/tka) = %{version}
Provides:       go(tailscale.com/tsconst) = %{version}
Provides:       go(tailscale.com/tstime) = %{version}
Provides:       go(tailscale.com/tsweb) = %{version}
Provides:       go(tailscale.com/tsweb/varz) = %{version}
Provides:       go(tailscale.com/types/appctype) = %{version}
Provides:       go(tailscale.com/types/dnstype) = %{version}
Provides:       go(tailscale.com/types/empty) = %{version}
Provides:       go(tailscale.com/types/ipproto) = %{version}
Provides:       go(tailscale.com/types/key) = %{version}
Provides:       go(tailscale.com/types/lazy) = %{version}
Provides:       go(tailscale.com/types/logger) = %{version}
Provides:       go(tailscale.com/types/netmap) = %{version}
Provides:       go(tailscale.com/types/opt) = %{version}
Provides:       go(tailscale.com/types/persist) = %{version}
Provides:       go(tailscale.com/types/preftype) = %{version}
Provides:       go(tailscale.com/types/result) = %{version}
Provides:       go(tailscale.com/types/structs) = %{version}
Provides:       go(tailscale.com/types/tkatype) = %{version}
Provides:       go(tailscale.com/types/views) = %{version}
Provides:       go(tailscale.com/util/bufiox) = %{version}
Provides:       go(tailscale.com/util/cibuild) = %{version}
Provides:       go(tailscale.com/util/clientmetric) = %{version}
Provides:       go(tailscale.com/util/cloudenv) = %{version}
Provides:       go(tailscale.com/util/ctxkey) = %{version}
Provides:       go(tailscale.com/util/deephash) = %{version}
Provides:       go(tailscale.com/util/dirwalk) = %{version}
Provides:       go(tailscale.com/util/dnsname) = %{version}
Provides:       go(tailscale.com/util/eventbus) = %{version}
Provides:       go(tailscale.com/util/hashx) = %{version}
Provides:       go(tailscale.com/util/lineiter) = %{version}
Provides:       go(tailscale.com/util/mak) = %{version}
Provides:       go(tailscale.com/util/nocasemaps) = %{version}
Provides:       go(tailscale.com/util/rands) = %{version}
Provides:       go(tailscale.com/util/set) = %{version}
Provides:       go(tailscale.com/util/slicesx) = %{version}
Provides:       go(tailscale.com/util/syspolicy/internal) = %{version}
Provides:       go(tailscale.com/util/syspolicy/pkey) = %{version}
Provides:       go(tailscale.com/util/syspolicy/policyclient) = %{version}
Provides:       go(tailscale.com/util/syspolicy/ptype) = %{version}
Provides:       go(tailscale.com/util/syspolicy/setting) = %{version}
Provides:       go(tailscale.com/util/testenv) = %{version}
Provides:       go(tailscale.com/util/usermetric) = %{version}
Provides:       go(tailscale.com/util/vizerror) = %{version}
Provides:       go(tailscale.com/util/winutil) = %{version}
Provides:       go(tailscale.com/util/winutil/winenv) = %{version}
Provides:       go(tailscale.com/version) = %{version}
Provides:       go(tailscale.com/version/distro) = %{version}
Provides:       go(tailscale.com/wgengine/filter/filtertype) = %{version}

Requires:       go(github.com/coder/websocket)
Requires:       go(github.com/fxamacker/cbor/v2)
Requires:       go(github.com/go-json-experiment/json)
Requires:       go(github.com/hdevalence/ed25519consensus)
Requires:       go(github.com/jsimonetti/rtnetlink)
Requires:       go(github.com/mdlayher/netlink)
Requires:       go(github.com/mitchellh/go-ps)
Requires:       go(go4.org/mem)
Requires:       go(go4.org/netipx)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)

%description
This package provides the reusable Tailscale Go client, IPN state, tailcfg,
and supporting core library packages from the tailscale.com module.

%install
# Install the tailscale.com client/ipn/tailcfg package closure and embedded
# assets under their canonical GOPATH paths.
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
for f in *.go VERSION.txt ALPINE.txt go.toolchain.rev go.toolchain.next.rev LICENSE PATENTS README.md go.mod; do
    case "$f" in
        *_test.go) continue ;;
    esac
    [ -f "$f" ] && cp -a "$f" %{buildroot}%{go_sys_gopath}/%{go_import_path}/
done
for pkg in %{tailscale_subdirs}; do
    dst="%{buildroot}%{go_sys_gopath}/%{go_import_path}/$pkg"
    install -d "$dst"
    for f in "$pkg"/*; do
        [ -f "$f" ] || continue
        case "$f" in
            *_test.go) continue ;;
        esac
        cp -a "$f" "$dst/"
    done
done
# Preserve embedded debug HTTP assets referenced by util/eventbus/debughttp.go.
cp -a util/eventbus/assets %{buildroot}%{go_sys_gopath}/%{go_import_path}/util/eventbus/
%go_generate_provides -i %{go_import_path} -v %{version}

%check
%go_common
# Verify that every installed tailscale.com library package compiles cleanly
# against the distribution Go packages.
install -d %{_builddir}/go/src/%{go_import_path}
cp -a %{buildroot}%{go_sys_gopath}/%{go_import_path}/. %{_builddir}/go/src/%{go_import_path}/
%__go build %{go_build_flags_default} %{go_import_path}/...

%files
%doc README.md
%license LICENSE PATENTS
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
