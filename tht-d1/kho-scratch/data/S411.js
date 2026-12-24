makeLesson("S411", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "go",
        -40,
        -50
      ],
      [
        "say",
        "Kéo nắng"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "send",
        "Kéo"
      ]
    ],
    [
      0,
      [
        "receive",
        "Kéo"
      ],
      [
        "go",
        -40,
        40
      ],
      [
        "either",
        [
          ">",
          [
            "height"
          ],
          0
        ],
        [
          [
            "send",
            "Nắng"
          ]
        ],
        [
          [
            "say",
            "Còn đêm"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Nắng"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "say",
        "Ngày"
      ]
    ]
  ],
  "vars": [],
  "lists": {},
  "hiddenVars": [],
  "bugs": [
    {
      "path": [
        2,
        3,
        1
      ],
      "kind": "condition",
      "wrong": [
        "<",
        [
          "height"
        ],
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": -40,
    "y": 40,
    "startX": -40,
    "say": "Ngày",
    "wear": 1
  },
  "hint": "Dưới mốc:Đổi vượt chân trời thành còn ở dưới.",
  "positions": [
    [
      -40,
      -50
    ],
    [
      60,
      -10
    ],
    [
      0,
      0
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Mặt Trời. Mặt trời lên khỏi mốc chân trời thì mầm quay về nắng. Nếu mặt trời còn dưới mốc, mầm giữ nguyên.",
    "call": "Hiện khoảnh khắc bắt đầu ngày",
    "alt": 4
  }
});
