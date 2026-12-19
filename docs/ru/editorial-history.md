# Редакционная история — снимок указателя до выпуска

Этот исторический документ сохраняет прежний русскоязычный указатель со ссылками на обе языковые редакции и сведениями о ревью на коммите `91395141bfbfc07f351194ff8f23196746eaebd5`. Указания о рабочей ветке и ожидавшихся решениях относятся к документам той ревизии, а не к текущему статусу выпуска GitHub. Для навигации используйте [актуальный русский указатель](README.md).

---

# Harmonious Future Framework на русском языке

**Автор концепции Harmonious Future Framework** · Сергей Черёмуш

[English index](../en/README.md) · [О проекте](../../README.md) · [Готовность к выпуску](../../RELEASE_READINESS.md)

Здесь собраны двуязычные редакции, подготовленные к выпуску. Выпуск ещё не утверждён. Можно начать с [манифеста](manifesto.md) или сразу открыть [Framework](open-mission-framework-v1.0.md). В приложениях A и B будущее описано глазами человека, который уже пережил возможное событие. Даты задают время действия сценария.

[Глоссарий](../glossary.md) · [Исходный TXT с приложением A](open-mission-framework-v1.0.txt) · [Изменения после ревью](../../REVIEW_RESPONSE.md)

## Тексты на двух языках

Переводы из PR #3 и #5 и редакционные уточнения из PR #6 и #8 включены в рабочую ветку.

| Документ | Русская редакция | Английский перевод | Что внутри |
| --- | --- | --- | --- |
| Манифест | [12 принципов](manifesto.md) | [Manifesto](../en/manifesto.md) | Текст позднего плаката без иллюстраций. Автор выбрал 12 принципов. |
| Open Mission Framework v1.0 | [Основной текст](open-mission-framework-v1.0.md) | [Framework](../en/open-mission-framework-v1.0.md) | 51 раздел, с 0 по 50. В том же русском файле находится приложение A. |
| Приложение A | [Атлас сценариев](open-mission-framework-v1.0.md#appendix-a) | [Seed Atlas](../en/appendix-a-future-memory-seed-atlas.md) | 40 сценариев, по одному на каждую сферу. |
| Приложение B | [Библиотека сценариев](appendix-b-scenario-library.md) | [Scenario Library](../en/appendix-b/README.md) | 600 пар. В переводе четыре части по 150 пар. В FMC-0020 уточнена роль ИИ-компаньонов, в FMC-0499 и FMC-0539 указан срок 18 лет. |
| Приложение C v0.1 | [Отбор проектов](appendix-c-civilization-roi-v0.1.md) | [Civilization ROI](../en/appendix-c-civilization-roi-v0.1.md) | Разделы 0–42. Баллы приведены для примера. Автор подтвердил, что Active Mission Portfolio будет отдельным документом (§41). |
| Приложение D v0.3 | [Гармоничная экономика](appendix-d-harmonious-economy-v0.3.md) | [Harmonious Economy](../en/appendix-d-harmonious-economy-v0.3.md) | Разделы 0–25. Исследовательская модель с примерами расчётов. |
| Trust-Based Contribution Economy v0.1 | [Концепция и примеры](trust-based-contribution-economy-v0.1.md) | [Concept and playbook](../en/trust-based-contribution-economy-v0.1.md) | Отдельная исследовательская гипотеза. Обе редакции сверены в [#4](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/4). |
| Activation Strategy v1.0 | [Стратегия активации](activation-strategy-v1.0.md) | [Activation Strategy](../en/activation-strategy-v1.0.md) | 12 разделов. ChatGPT восстановил черновик по обсуждениям. Автор принял его с учётом GEO за рабочую основу. |
| Open Source Strategy v1.0 | [Открытая миссия и сообщество](open-source-strategy-v1.0.md) | [Open Source Strategy](../en/open-source-strategy-v1.0.md) | Разделы 01–08. Обе стратегии дополнены 16 декабря. |
| GEO v0.1 | [Стратегия](geo-strategy-v0.1.md) | [AI discovery](../en/geo-strategy-v0.1.md) | Два пути к участию, площадки и восемь вопросов для проверки. |
| FMC-0021 · пример v0.1 | [Проверка навигатора](ai-route-test.md) | [Route test](../en/ai-route-test.md) | Три [вымышленных случая в JSON](../examples/FMC-0021.json). Claude Code сверил пример и GEO в PR #8. |

## Где посмотреть замечания

ChatGPT сверил переводы Claude Code с русскими текстами. [Обсуждение Framework, A и B](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/3) и [обсуждение D](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/5) содержат замечания и результаты повторной проверки. Доступны также примечания переводчика [к Framework и A–B](../en/translation-notes.md) и [к D](../en/appendix-d-translation-notes.md).

[Проверка Claude Code](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/4) относится к более ранней версии. Последующая сверка Claude Code охватывает обе стратегии (ревизия `a3cb11a2`), C, манифест и GEO (ревизия `3b7cae61`, [PR #8](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/8)). См. [запись проверок](../../RELEASE_READINESS.md). Claude Code дополнительно сверил четыре исправленные пары B и поздние двуязычные уточнения D и Trust-Based Contribution Economy на ревизии `a6253d9c07cdb12873c0110faef7bab236416fb0` ([ревью PR #9](https://github.com/HarmoniousFutureFramework/open-mission-framework/pull/9#pullrequestreview-6423092857)); расхождений смысла в проверенных местах не выявлено. AI-ревью консультативное, решение автора по выпуску впереди.

Планы, примеры и сроки не создают обязательств. Сергей Черёмуш подтвердил права на свои материалы и разрешил их публикацию и перевод под CC BY-SA 4.0 с согласованными исключениями. Проверка остальных прав и утверждение выпуска остаются отдельными шагами. См. [лицензионную политику](../../LICENSING.md) и [правила участия](../../CONTRIBUTING.md).
