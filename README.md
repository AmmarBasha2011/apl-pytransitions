Last updated: 2026-12-07

# مكتبة pytransitions للغة APL

مكتبة transitions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `transitions`.

## التثبيت

```
عمار مكتبة تحميل pytransitions
```

أو من داخل مشروعك:

```apl
استورد transitions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `transitions`، فلازم تكون متسطبة:

```
pip install pytransitions
```

## الكلمات اللي بتضيفها

**192 عنصراً عربياً** (الدوال: 192، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ترانسيتيونس_كور_ترانسيتيون` | `transitions.core.Transition` | دالة |
| `ترانسيتيونس_كور_ترانسيتيون_أضف_رد_نداء` | `transitions.core.Transition.add_callback` | دالة |
| `ترانسيتيونس_كور_ترانسيتيون_يكسيكوت` | `transitions.core.Transition.execute` | دالة |
| `ترانسيتيونس_كور_حالة` | `transitions.core.State` | دالة |
| `ترانسيتيونس_كور_حالة_أضف_رد_نداء` | `transitions.core.State.add_callback` | دالة |
| `ترانسيتيونس_كور_حالة_يكسيت` | `transitions.core.State.exit` | دالة |
| `ترانسيتيونس_كور_حالة_ينتير` | `transitions.core.State.enter` | دالة |
| `ترانسيتيونس_كور_شرط` | `transitions.core.Condition` | دالة |
| `ترانسيتيونس_كور_شرط_تشيك` | `transitions.core.Condition.check` | دالة |
| `ترانسيتيونس_كور_ليستيفي` | `transitions.core.listify` | دالة |
| `ترانسيتيونس_كور_ماتشين` | `transitions.core.Machine` | دالة |
| `ترانسيتيونس_كور_ماتشين_أضف_ترانسيتيون` | `transitions.core.Machine.add_transition` | دالة |
| `ترانسيتيونس_كور_ماتشين_أضف_ترانسيتيونس` | `transitions.core.Machine.add_transitions` | دالة |
| `ترانسيتيونس_كور_ماتشين_أضف_حالة` | `transitions.core.Machine.add_state` | دالة |
| `ترانسيتيونس_كور_ماتشين_أضف_ستاتيس` | `transitions.core.Machine.add_states` | دالة |
| `ترانسيتيونس_كور_ماتشين_أضف_موديل` | `transitions.core.Machine.add_model` | دالة |
| `ترانسيتيونس_كور_ماتشين_أضف_ورديريد_ترانسيتيونس` | `transitions.core.Machine.add_ordered_transitions` | دالة |
| `ترانسيتيونس_كور_ماتشين_احذف_ترانسيتيون` | `transitions.core.Machine.remove_transition` | دالة |
| `ترانسيتيونس_كور_ماتشين_احذف_موديل` | `transitions.core.Machine.remove_model` | دالة |
| `ترانسيتيونس_كور_ماتشين_جلب_ترانسيتيونس` | `transitions.core.Machine.get_transitions` | دالة |
| `ترانسيتيونس_كور_ماتشين_جلب_تريجيرس` | `transitions.core.Machine.get_triggers` | دالة |
| `ترانسيتيونس_كور_ماتشين_جلب_حالة` | `transitions.core.Machine.get_state` | دالة |
| `ترانسيتيونس_كور_ماتشين_جلب_موديل_حالة` | `transitions.core.Machine.get_model_state` | دالة |
| `ترانسيتيونس_كور_ماتشين_خطأ` | `transitions.core.MachineError` | دالة |
| `ترانسيتيونس_كور_ماتشين_ديسباتش` | `transitions.core.Machine.dispatch` | دالة |
| `ترانسيتيونس_كور_ماتشين_رد_نداء` | `transitions.core.Machine.callback` | دالة |
| `ترانسيتيونس_كور_ماتشين_ريسولف_كالابل` | `transitions.core.Machine.resolve_callable` | دالة |
| `ترانسيتيونس_كور_ماتشين_ضبط_حالة` | `transitions.core.Machine.set_state` | دالة |
| `ترانسيتيونس_كور_ماتشين_كالباكس` | `transitions.core.Machine.callbacks` | دالة |
| `ترانسيتيونس_كور_ماتشين_هل_حالة` | `transitions.core.Machine.is_state` | دالة |
| `ترانسيتيونس_كور_يفينت` | `transitions.core.Event` | دالة |
| `ترانسيتيونس_كور_يفينت_أضف_ترانسيتيون` | `transitions.core.Event.add_transition` | دالة |
| `ترانسيتيونس_كور_يفينت_أضف_رد_نداء` | `transitions.core.Event.add_callback` | دالة |
| `ترانسيتيونس_كور_يفينت_بيانات` | `transitions.core.EventData` | دالة |
| `ترانسيتيونس_كور_يفينت_بيانات_حدّث` | `transitions.core.EventData.update` | دالة |
| `ترانسيتيونس_كور_يفينت_تريجير` | `transitions.core.Event.trigger` | دالة |
| `ترانسيتيونس_يكسبيريمينتال_وتيلس_أضف_ترانسيتيونس` | `transitions.experimental.utils.add_transitions` | دالة |
| `ترانسيتيونس_يكسبيريمينتال_وتيلس_ترانسيتيون` | `transitions.experimental.utils.transition` | دالة |
| `ترانسيتيونس_يكسبيريمينتال_وتيلس_تريجير_بلاسيهولدير` | `transitions.experimental.utils.TriggerPlaceholder` | دالة |
| `ترانسيتيونس_يكسبيريمينتال_وتيلس_جينيرات_أساس_موديل` | `transitions.experimental.utils.generate_base_model` | دالة |
| `ترانسيتيونس_يكسبيريمينتال_وتيلس_ويث_موديل_ديفينيتيونس` | `transitions.experimental.utils.with_model_definitions` | دالة |
| `ترانسيتيونس_يكسبيريمينتال_وتيلس_يفينت` | `transitions.experimental.utils.event` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ترانسيتيون` | `transitions.extensions.asyncio.AsyncTransition` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ترانسيتيون_يكسيكوت` | `transitions.extensions.asyncio.AsyncTransition.execute` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_حالة` | `transitions.extensions.asyncio.AsyncState` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_حالة_يكسيت` | `transitions.extensions.asyncio.AsyncState.exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_حالة_ينتير` | `transitions.extensions.asyncio.AsyncState.enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_شرط` | `transitions.extensions.asyncio.AsyncCondition` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_شرط_تشيك` | `transitions.extensions.asyncio.AsyncCondition.check` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين` | `transitions.extensions.asyncio.AsyncMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_أضف_موديل` | `transitions.extensions.asyncio.AsyncMachine.add_model` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_احذف_موديل` | `transitions.extensions.asyncio.AsyncMachine.remove_model` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_اويت_كل` | `transitions.extensions.asyncio.AsyncMachine.await_all` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_بروسيس_كونتيكست` | `transitions.extensions.asyncio.AsyncMachine.process_context` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_ديسباتش` | `transitions.extensions.asyncio.AsyncMachine.dispatch` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_رد_نداء` | `transitions.extensions.asyncio.AsyncMachine.callback` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_سويتش_موديل_كونتيكست` | `transitions.extensions.asyncio.AsyncMachine.switch_model_context` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_كالباكس` | `transitions.extensions.asyncio.AsyncMachine.callbacks` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة` | `transitions.extensions.asyncio.AsyncTimeout` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة_إنشاء_تيمير` | `transitions.extensions.asyncio.AsyncTimeout.create_timer` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة_يكسيت` | `transitions.extensions.asyncio.AsyncTimeout.exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة_ينتير` | `transitions.extensions.asyncio.AsyncTimeout.enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_يفينت` | `transitions.extensions.asyncio.AsyncEvent` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_يفينت_بيانات` | `transitions.extensions.asyncio.AsyncEventData` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_يفينت_تريجير` | `transitions.extensions.asyncio.AsyncEvent.trigger` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_ترانسيتيون` | `transitions.extensions.asyncio.NestedAsyncTransition` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_حالة` | `transitions.extensions.asyncio.NestedAsyncState` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_حالة_سكوبيد_يكسيت` | `transitions.extensions.asyncio.NestedAsyncState.scoped_exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_حالة_سكوبيد_ينتير` | `transitions.extensions.asyncio.NestedAsyncState.scoped_enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_يفينت` | `transitions.extensions.asyncio.NestedAsyncEvent` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_يفينت_تريجير_نيستيد` | `transitions.extensions.asyncio.NestedAsyncEvent.trigger_nested` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_هيرارتشيكال_اسينك_ماتشين` | `transitions.extensions.asyncio.HierarchicalAsyncMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_اسينسيو_هيرارتشيكال_اسينك_ماتشين_تريجير_يفينت` | `transitions.extensions.asyncio.HierarchicalAsyncMachine.trigger_event` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف` | `transitions.extensions.diagrams_base.BaseGraph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_جلب_جراف` | `transitions.extensions.diagrams_base.BaseGraph.get_graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_جينيرات` | `transitions.extensions.diagrams_base.BaseGraph.generate` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_ريسيت_ستيلينج` | `transitions.extensions.diagrams_base.BaseGraph.reset_styling` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_base.BaseGraph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_base.BaseGraph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف` | `transitions.extensions.diagrams_pygraphviz.Graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_جلب_جراف` | `transitions.extensions.diagrams_pygraphviz.Graph.get_graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_جينيرات` | `transitions.extensions.diagrams_pygraphviz.Graph.generate` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_ريسيت_ستيلينج` | `transitions.extensions.diagrams_pygraphviz.Graph.reset_styling` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_pygraphviz.Graph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_pygraphviz.Graph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_نيستيد_جراف` | `transitions.extensions.diagrams_pygraphviz.NestedGraph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_نيستيد_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_pygraphviz.NestedGraph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_نيستيد_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_pygraphviz.NestedGraph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ترانسيتيون_جراف_سوبورت` | `transitions.extensions.diagrams.TransitionGraphSupport` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين` | `transitions.extensions.diagrams.GraphMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_أضف_ترانسيتيون` | `transitions.extensions.diagrams.GraphMachine.add_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_أضف_ستاتيس` | `transitions.extensions.diagrams.GraphMachine.add_states` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_أضف_موديل` | `transitions.extensions.diagrams.GraphMachine.add_model` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_احذف_ترانسيتيون` | `transitions.extensions.diagrams.GraphMachine.remove_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_جلب_كومبينيد_جراف` | `transitions.extensions.diagrams.GraphMachine.get_combined_graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف` | `transitions.extensions.diagrams_graphviz.Graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_جلب_جراف` | `transitions.extensions.diagrams_graphviz.Graph.get_graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_جينيرات` | `transitions.extensions.diagrams_graphviz.Graph.generate` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_دراو` | `transitions.extensions.diagrams_graphviz.Graph.draw` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_ريسيت_ستيلينج` | `transitions.extensions.diagrams_graphviz.Graph.reset_styling` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_graphviz.Graph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_graphviz.Graph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_صفّي_ستاتيس` | `transitions.extensions.diagrams_graphviz.filter_states` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_نيستيد_جراف` | `transitions.extensions.diagrams_graphviz.NestedGraph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_نيستيد_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_graphviz.NestedGraph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_نيستيد_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_graphviz.NestedGraph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف` | `transitions.extensions.diagrams_mermaid.Graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_جلب_جراف` | `transitions.extensions.diagrams_mermaid.Graph.get_graph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_جينيرات` | `transitions.extensions.diagrams_mermaid.Graph.generate` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_ريسيت_ستيلينج` | `transitions.extensions.diagrams_mermaid.Graph.reset_styling` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_mermaid.Graph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_mermaid.Graph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_ديجراف_موك` | `transitions.extensions.diagrams_mermaid.DigraphMock` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_ديجراف_موك_دراو` | `transitions.extensions.diagrams_mermaid.DigraphMock.draw` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_نيستيد_جراف` | `transitions.extensions.diagrams_mermaid.NestedGraph` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_نيستيد_جراف_ضبط_بريفياوس_ترانسيتيون` | `transitions.extensions.diagrams_mermaid.NestedGraph.set_previous_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_نيستيد_جراف_ضبط_نود_ستيل` | `transitions.extensions.diagrams_mermaid.NestedGraph.set_node_style` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_نيستيد_جراف_ترانسيتيون` | `transitions.extensions.diagrams.NestedGraphTransition` | دالة |
| `ترانسيتيونس_يكستينسيونس_دياجرامس_هيرارتشيكال_جراف_ماتشين` | `transitions.extensions.diagrams.HierarchicalGraphMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_أضف_حالة_فيتوريس` | `transitions.extensions.states.add_state_features` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_إعادة_محاولة` | `transitions.extensions.states.Retry` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_إعادة_محاولة_ينتير` | `transitions.extensions.states.Retry.enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_تاجس` | `transitions.extensions.states.Tags` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_خطأ` | `transitions.extensions.states.Error` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_خطأ_ينتير` | `transitions.extensions.states.Error.enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل` | `transitions.extensions.states.Volatile` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل_وبجيكت` | `transitions.extensions.states.VolatileObject` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل_يكسيت` | `transitions.extensions.states.Volatile.exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل_ينتير` | `transitions.extensions.states.Volatile.enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_مهلة` | `transitions.extensions.states.Timeout` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_مهلة_يكسيت` | `transitions.extensions.states.Timeout.exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_ستاتيس_مهلة_ينتير` | `transitions.extensions.states.Timeout.enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_اسينك_جراف_ماتشين` | `transitions.extensions.factory.AsyncGraphMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_جراف_ماتشين` | `transitions.extensions.factory.LockedGraphMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_جراف_ماتشين_فورمات_ريفيرينسيس` | `transitions.extensions.factory.LockedGraphMachine.format_references` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_هيرارتشيكال_جراف_ماتشين` | `transitions.extensions.factory.LockedHierarchicalGraphMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_هيرارتشيكال_جراف_ماتشين_فورمات_ريفيرينسيس` | `transitions.extensions.factory.LockedHierarchicalGraphMachine.format_references` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_هيرارتشيكال_ماتشين` | `transitions.extensions.factory.LockedHierarchicalMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_ماتشين_فاكتوري` | `transitions.extensions.factory.MachineFactory` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_ماتشين_فاكتوري_جلب_بريديفينيد` | `transitions.extensions.factory.MachineFactory.get_predefined` | دالة |
| `ترانسيتيونس_يكستينسيونس_فاكتوري_هيرارتشيكال_اسينك_جراف_ماتشين` | `transitions.extensions.factory.HierarchicalAsyncGraphMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_بيكلابل_قفل` | `transitions.extensions.locking.PicklableLock` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_ماتشين` | `transitions.extensions.locking.LockedMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_ماتشين_أضف_موديل` | `transitions.extensions.locking.LockedMachine.add_model` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_ماتشين_احذف_موديل` | `transitions.extensions.locking.LockedMachine.remove_model` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_يفينت` | `transitions.extensions.locking.LockedEvent` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_يفينت_تريجير` | `transitions.extensions.locking.LockedEvent.trigger` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_نيستيد` | `transitions.extensions.locking.nested` | دالة |
| `ترانسيتيونس_يكستينسيونس_لوكينج_يدينت_ماناجير` | `transitions.extensions.locking.IdentManager` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ريب` | `transitions.extensions.markup.rep` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين` | `transitions.extensions.markup.MarkupMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_أضف_ترانسيتيون` | `transitions.extensions.markup.MarkupMachine.add_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_أضف_ستاتيس` | `transitions.extensions.markup.MarkupMachine.add_states` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_احذف_ترانسيتيون` | `transitions.extensions.markup.MarkupMachine.remove_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_جلب_ماركوب_إعداد` | `transitions.extensions.markup.MarkupMachine.get_markup_config` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_فورمات_ريفيرينسيس` | `transitions.extensions.markup.MarkupMachine.format_references` | دالة |
| `ترانسيتيونس_يكستينسيونس_ماركوب_هيرارتشيكال_ماركوب_ماتشين` | `transitions.extensions.markup.HierarchicalMarkupMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_ريسولف_وردير` | `transitions.extensions.nesting.resolve_order` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_فونكتيون_غلاف` | `transitions.extensions.nesting.FunctionWrapper` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_فونكتيون_غلاف_أضف` | `transitions.extensions.nesting.FunctionWrapper.add` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_ترانسيتيون` | `transitions.extensions.nesting.NestedTransition` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة` | `transitions.extensions.nesting.NestedState` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_أضف_سوبستات` | `transitions.extensions.nesting.NestedState.add_substate` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_أضف_سوبستاتيس` | `transitions.extensions.nesting.NestedState.add_substates` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_سكوبيد_يكسيت` | `transitions.extensions.nesting.NestedState.scoped_exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_سكوبيد_ينتير` | `transitions.extensions.nesting.NestedState.scoped_enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت` | `transitions.extensions.nesting.NestedEvent` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت_بيانات` | `transitions.extensions.nesting.NestedEventData` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت_تريجير` | `transitions.extensions.nesting.NestedEvent.trigger` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت_تريجير_نيستيد` | `transitions.extensions.nesting.NestedEvent.trigger_nested` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين` | `transitions.extensions.nesting.HierarchicalMachine` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_ترانسيتيون` | `transitions.extensions.nesting.HierarchicalMachine.add_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_ستاتيس` | `transitions.extensions.nesting.HierarchicalMachine.add_states` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_موديل` | `transitions.extensions.nesting.HierarchicalMachine.add_model` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_ورديريد_ترانسيتيونس` | `transitions.extensions.nesting.HierarchicalMachine.add_ordered_transitions` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_إلى_حالة` | `transitions.extensions.nesting.HierarchicalMachine.to_state` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_احذف_ترانسيتيون` | `transitions.extensions.nesting.HierarchicalMachine.remove_transition` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_بويلد_حالة_تري` | `transitions.extensions.nesting.HierarchicalMachine.build_state_tree` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_تريجير_يفينت` | `transitions.extensions.nesting.HierarchicalMachine.trigger_event` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_ترانسيتيونس` | `transitions.extensions.nesting.HierarchicalMachine.get_transitions` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_تريجيرس` | `transitions.extensions.nesting.HierarchicalMachine.get_triggers` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_جلوبال_اسم` | `transitions.extensions.nesting.HierarchicalMachine.get_global_name` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_حالة` | `transitions.extensions.nesting.HierarchicalMachine.get_state` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_ستاتيس` | `transitions.extensions.nesting.HierarchicalMachine.get_states` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_نيستيد_ترانسيتيونس` | `transitions.extensions.nesting.HierarchicalMachine.get_nested_transitions` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_نيستيد_تريجيرس` | `transitions.extensions.nesting.HierarchicalMachine.get_nested_triggers` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_نيستيد_حالة_ناميس` | `transitions.extensions.nesting.HierarchicalMachine.get_nested_state_names` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_ضبط_حالة` | `transitions.extensions.nesting.HierarchicalMachine.set_state` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_عند_يكسيت` | `transitions.extensions.nesting.HierarchicalMachine.on_exit` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_عند_ينتير` | `transitions.extensions.nesting.HierarchicalMachine.on_enter` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_هل_حالة` | `transitions.extensions.nesting.HierarchicalMachine.is_state` | دالة |
| `ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_يملك_تريجير` | `transitions.extensions.nesting.HierarchicalMachine.has_trigger` | دالة |
