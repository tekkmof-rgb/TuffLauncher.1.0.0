import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick3D

ApplicationWindow {
    id: root
    width: 1440
    height: 900
    minimumWidth: 1120
    minimumHeight: 720
    visible: true
    title: "TUFF CONTROL CENTER"
    color: "#090a0d"

    property string activePage: "OVERVIEW"
    property color accent: "#9b8cff"


    Rectangle {
        anchors.fill: parent
        color: "#090a0d"
        gradient: Gradient {
            GradientStop { position: 0.0; color: "#0b0c10" }
            GradientStop { position: 1.0; color: "#08090c" }
        }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        Rectangle {
            Layout.preferredWidth: 236
            Layout.fillHeight: true
            color: "#0c0e12"
            border.color: "#1d2028"
            border.width: 1

            ColumnLayout {
                anchors.fill: parent
                anchors.leftMargin: 22
                anchors.rightMargin: 18
                anchors.topMargin: 28
                anchors.bottomMargin: 22
                spacing: 0

                RowLayout {
                    spacing: 12
                    Rectangle {
                        width: 36; height: 36; radius: 10
                        color: "#171923"; border.color: "#343044"
                        Text { anchors.centerIn: parent; text: "T"; color: "#d8d2ff"; font.pixelSize: 20; font.weight: Font.DemiBold }
                    }
                    Column {
                        spacing: 2
                        Text { text: "TUFF"; color: "#f0eff5"; font.pixelSize: 16; font.weight: Font.Bold; font.letterSpacing: 2.4 }
                        Text { text: "CONTROL CENTER"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 1.5 }
                    }
                }

                Item { Layout.preferredHeight: 54 }
                Text { text: "WORKSPACE"; color: "#555965"; font.pixelSize: 9; font.letterSpacing: 2; leftPadding: 8 }
                Item { Layout.preferredHeight: 12 }

                Repeater {
                    model: [
                        ["OVERVIEW", "⌂"], ["GAMES", "▣"], ["MUSIC", "♫"],
                        ["OPTIMIZER", "◈"], ["SETTINGS", "⚙"]
                    ]
                    delegate: Rectangle {
                        required property var modelData
                        Layout.fillWidth: true
                        Layout.preferredHeight: 46
                        radius: 9
                        color: root.activePage === modelData[0] ? "#191923" : "transparent"
                        border.color: root.activePage === modelData[0] ? "#343044" : "transparent"
                        Row {
                            anchors.fill: parent
                            anchors.leftMargin: 13
                            spacing: 14
                            Text {
                                width: 20; anchors.verticalCenter: parent.verticalCenter
                                text: modelData[1]; color: root.activePage === modelData[0] ? "#c4baff" : "#747783"
                                font.pixelSize: 17
                            }
                            Text {
                                anchors.verticalCenter: parent.verticalCenter
                                text: modelData[0]; color: root.activePage === modelData[0] ? "#f1effa" : "#8b8d98"
                                font.pixelSize: 10; font.letterSpacing: 1.5; font.weight: Font.DemiBold
                            }
                        }
                        MouseArea { anchors.fill: parent; onClicked: root.activePage = modelData[0]; cursorShape: Qt.PointingHandCursor }
                    }
                }

                Item { Layout.fillHeight: true }
                Rectangle {
                    Layout.fillWidth: true; height: 1; color: "#20222a"
                }
                Item { Layout.preferredHeight: 18 }
                Text { text: "TUFF CORE  /  0.1.0"; color: "#656875"; font.pixelSize: 9; font.letterSpacing: 1.1 }
                Text { text: "YOUR GAMING SPACE"; color: "#41444e"; font.pixelSize: 8; font.letterSpacing: 1.4; topPadding: 6 }
            }
        }

        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 0

            RowLayout {
                Layout.fillWidth: true
                Layout.preferredHeight: 82
                Layout.leftMargin: 34
                Layout.rightMargin: 34
                Text {
                    text: root.activePage
                    color: "#f1f0f5"; font.pixelSize: 12; font.weight: Font.DemiBold; font.letterSpacing: 2.2
                }
                Item { Layout.fillWidth: true }
                Rectangle {
                    radius: 8; color: "#111319"; border.color: "#242630"
                    Layout.preferredWidth: 126; Layout.preferredHeight: 34
                    Row { anchors.centerIn: parent; spacing: 8
                        Rectangle { width: 6; height: 6; radius: 3; color: "#8f82df"; anchors.verticalCenter: parent.verticalCenter }
                        Text { text: "SYSTEM ONLINE"; color: "#a7a5b1"; font.pixelSize: 8; font.letterSpacing: 1.1; anchors.verticalCenter: parent.verticalCenter }
                    }
                }
            }

            Rectangle { Layout.fillWidth: true; height: 1; color: "#1b1e26" }

            Flickable {
                Layout.fillWidth: true
                Layout.fillHeight: true
                contentHeight: body.implicitHeight + 70
                clip: true

                ColumnLayout {
                    id: body
                    width: parent.width
                    spacing: 22
                    anchors.leftMargin: 34
                    anchors.rightMargin: 34
                    anchors.topMargin: 26

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 22
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 8
                            Text { text: "YOUR GAMING SPACE"; color: "#777985"; font.pixelSize: 9; font.letterSpacing: 2.2 }
                            Text { text: "CONTROL.\\nWITHOUT LIMITS."; color: "#f1eff7"; font.pixelSize: 34; font.weight: Font.Light; font.letterSpacing: 1.1; lineHeight: 1.05 }
                            Text { text: "A CLEAN SPACE FOR YOUR GAMES AND SYSTEM."; color: "#777985"; font.pixelSize: 9; font.letterSpacing: 1.1 }
                            Item { Layout.preferredHeight: 8 }
                            Row {
                                spacing: 10
                                Rectangle {
                                    width: 132; height: 38; radius: 8; color: "#c5baff"
                                    Text { anchors.centerIn: parent; text: "OPEN GAMES"; color: "#111018"; font.pixelSize: 9; font.weight: Font.Bold; font.letterSpacing: 1.1 }
                                    MouseArea { anchors.fill: parent; onClicked: root.activePage = "GAMES"; cursorShape: Qt.PointingHandCursor }
                                }
                                Rectangle {
                                    width: 112; height: 38; radius: 8; color: "#111319"; border.color: "#2a2d37"
                                    Text { anchors.centerIn: parent; text: "OPTIMIZER"; color: "#c5c6cf"; font.pixelSize: 9; font.letterSpacing: 1 }
                                    MouseArea { anchors.fill: parent; onClicked: root.activePage = "OPTIMIZER"; cursorShape: Qt.PointingHandCursor }
                                }
                            }
                        }

                        Rectangle {
                            Layout.preferredWidth: 470
                            Layout.preferredHeight: 310
                            radius: 18
                            color: "#0e1016"
                            border.color: "#242630"
                            clip: true

                            View3D {
                                anchors.fill: parent
                                camera: PerspectiveCamera {
                                    position: Qt.vector3d(0, 0, 680)
                                    clipFar: 3000
                                    fieldOfView: 38
                                }
                                environment: SceneEnvironment {
                                    clearColor: "#0e1016"
                                    backgroundMode: SceneEnvironment.Color
                                    antialiasingMode: SceneEnvironment.MSAA
                                    antialiasingQuality: SceneEnvironment.High
                                }
                                Node {
                                    id: sceneRoot
                                    property real rotationAngle: 0
                                    DirectionalLight { eulerRotation: Qt.vector3d(-35, -35, 0); brightness: 1.4 }
                                    PointLight { position: Qt.vector3d(0, 90, 240); color: "#aaa0ff"; brightness: 28; quadraticFade: 0.001 }
                                    Model {
                                        source: "#Cube"
                                        scale: Qt.vector3d(1.05, 1.05, 1.05)
                                        eulerRotation: Qt.vector3d(25, sceneRoot.rotationAngle, 18)
                                        materials: PrincipledMaterial { baseColor: "#242633"; metalness: 0.88; roughness: 0.22 }
                                    }
                                    Model {
                                        source: "#Cylinder"
                                        scale: Qt.vector3d(1.75, 0.055, 1.75)
                                        eulerRotation: Qt.vector3d(65, 0, 25)
                                        materials: PrincipledMaterial { baseColor: "#7770a8"; metalness: 0.9; roughness: 0.2 }
                                    }
                                    Model {
                                        source: "#Cylinder"
                                        scale: Qt.vector3d(1.72, 0.045, 1.72)
                                        eulerRotation: Qt.vector3d(-48, 0, -22)
                                        materials: PrincipledMaterial { baseColor: "#353044"; metalness: 0.95; roughness: 0.24 }
                                    }
                                    Model {
                                        source: "#Sphere"
                                        scale: Qt.vector3d(0.33, 0.33, 0.33)
                                        materials: PrincipledMaterial { baseColor: "#b7aaff"; emissiveFactor: Qt.vector3d(0.25, 0.18, 0.55); metalness: 0.65; roughness: 0.16 }
                                    }
                                }
                                NumberAnimation { id: spin; property: "rotationAngle"; target: sceneRoot; from: 0; to: 360; duration: 18000; loops: Animation.Infinite; running: true }
                                
                            }

                            Rectangle {
                                anchors.left: parent.left; anchors.bottom: parent.bottom
                                anchors.leftMargin: 20; anchors.bottomMargin: 18
                                color: "#151720"; radius: 7; border.color: "#30313e"
                                width: 116; height: 26
                                Row { anchors.centerIn: parent; spacing: 7
                                    Rectangle { width: 5; height: 5; radius: 3; color: "#a99bff"; anchors.verticalCenter: parent.verticalCenter }
                                    Text { text: "SYSTEM CORE"; color: "#c4c0d3"; font.pixelSize: 8; font.letterSpacing: 1.2; anchors.verticalCenter: parent.verticalCenter }
                                }
                            }
                        }
                    }

                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 14
                        Rectangle {
                            Layout.fillWidth: true; Layout.preferredHeight: 142; radius: 13
                            color: "#101218"; border.color: "#242630"
                            Column {
                                anchors.fill: parent; anchors.margins: 18; spacing: 9
                                Text { text: "SYSTEM MEMORY"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 1.7 }
                                Text { text: systemInfo.memoryLabel; color: "#eeeef5"; font.pixelSize: 22; font.weight: Font.Light }
                                Rectangle { width: parent.width; height: 4; radius: 2; color: "#252833"
                                    Rectangle { width: parent.width * systemInfo.memoryPercent / 100; height: parent.height; radius: 2; color: "#9a8cff" }
                                }
                                Text { text: "LIVE USAGE  /  " + systemInfo.memoryPercent + "%"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 1 }
                            }
                        }
                        Rectangle {
                            Layout.fillWidth: true; Layout.preferredHeight: 142; radius: 13
                            color: "#101218"; border.color: "#242630"
                            Column {
                                anchors.fill: parent; anchors.margins: 18; spacing: 10
                                Text { text: "QUICK LAUNCH"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 1.7 }
                                Row {
                                    spacing: 9
                                    Rectangle { width: 104; height: 40; radius: 8; color: "#191c25"; border.color: "#2b2e39"
                                        Text { anchors.centerIn: parent; text: "STEAM"; color: "#e1e0e9"; font.pixelSize: 9; font.letterSpacing: 1.1 }
                                        MouseArea { anchors.fill: parent; onClicked: systemInfo.launchSteam(); cursorShape: Qt.PointingHandCursor }
                                    }
                                    Rectangle { width: 104; height: 40; radius: 8; color: "#191c25"; border.color: "#2b2e39"
                                        Text { anchors.centerIn: parent; text: "DISCORD"; color: "#e1e0e9"; font.pixelSize: 9; font.letterSpacing: 1.1 }
                                        MouseArea { anchors.fill: parent; onClicked: systemInfo.launchDiscord(); cursorShape: Qt.PointingHandCursor }
                                    }
                                }
                                Text { text: "OPEN YOUR DAILY APPS"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 1 }
                            }
                        }
                        Rectangle {
                            Layout.fillWidth: true; Layout.preferredHeight: 142; radius: 13
                            color: "#101218"; border.color: "#242630"
                            Column {
                                anchors.fill: parent; anchors.margins: 18; spacing: 10
                                Text { text: "TUFF STATUS"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 1.7 }
                                Text { text: "READY"; color: "#eeeef5"; font.pixelSize: 22; font.weight: Font.Light }
                                Text { text: "CORE INTERFACE INITIALIZED"; color: "#777985"; font.pixelSize: 8; font.letterSpacing: 0.8 }
                                Text { text: systemInfo.platformLabel; color: "#9c91d9"; font.pixelSize: 8; font.letterSpacing: 1 }
                            }
                        }
                    }
                }
            }
        }
    }
}
