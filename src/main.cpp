#include <QGuiApplication>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include "systeminfo.h"

int main(int argc, char *argv[])
{
    QGuiApplication app(argc, argv);
    QGuiApplication::setApplicationName("TUFF CONTROL CENTER");
    QGuiApplication::setOrganizationName("TUFF");

    SystemInfo systemInfo;
    QQmlApplicationEngine engine;
    engine.rootContext()->setContextProperty("systemInfo", &systemInfo);
    engine.loadFromModule("TUFF", "Main");

    if (engine.rootObjects().isEmpty())
        return -1;

    return app.exec();
}
