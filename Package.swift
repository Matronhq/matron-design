// swift-tools-version: 6.0
import PackageDescription

// Wraps the generated token file so an app can depend on it as a Swift package pinned to a design commit.
// The file under generated/swift is written by tools/generate; do not edit it by hand.
let package = Package(
    name: "MatronTokens",
    platforms: [.iOS(.v18), .macOS(.v15)],
    products: [
        .library(name: "MatronTokens", targets: ["MatronTokens"]),
    ],
    targets: [
        .target(name: "MatronTokens", path: "generated/swift"),
    ]
)
