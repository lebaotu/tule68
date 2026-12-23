makeLesson("S033", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Cao",
        0
      ],
      [
        "go",
        -20,
        0
      ],
      [
        "say",
        "Sân chơi sẵn"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "set",
            "Đỉnh",
            60
          ],
          [
            "dy",
            20
          ],
          [
            "if",
            [
              ">",
              [
                "height"
              ],
              [
                "var",
                "Cao"
              ]
            ],
            [
              [
                "set",
                "Cao",
                [
                  "height"
                ]
              ]
            ]
          ],
          [
            "dy",
            20
          ],
          [
            "if",
            [
              ">",
              [
                "height"
              ],
              [
                "var",
                "Cao"
              ]
            ],
            [
              [
                "set",
                "Cao",
                [
                  "height"
                ]
              ]
            ]
          ],
          [
            "dy",
            20
          ],
          [
            "if",
            [
              ">",
              [
                "height"
              ],
              [
                "var",
                "Cao"
              ]
            ],
            [
              [
                "set",
                "Cao",
                [
                  "height"
                ]
              ]
            ]
          ],
          [
            "dy",
            -20
          ],
          [
            "dy",
            -20
          ],
          [
            "dy",
            -20
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Cao"
              ],
              [
                "var",
                "Đỉnh"
              ]
            ],
            [
              [
                "say",
                "Cao 60"
              ]
            ],
            [
              [
                "say",
                "Chưa tới"
              ]
            ]
          ],
          [
            "send",
            "Đo"
          ]
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Đo"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      1,
      [
        "receive",
        "Đo"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        140,
        20
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cao",
    "Đỉnh"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        1,
        2,
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "dy",
        10
      ]
    }
  ],
  "count": 1,
  "tests": {
    "y": 0,
    "startX": -20,
    "Cao": 60,
    "Đỉnh": 60,
    "say": "Cao 60"
  },
  "hint": "Hụt một nấc:Đổi nấc đầu từ 20 thành 10.",
  "positions": [
    [
      -20,
      0
    ],
    [
      80,
      -40
    ],
    [
      140,
      20
    ],
    [
      -160,
      90
    ]
  ],
  "upright": true,
  "sizes": [
    80,
    36,
    36,
    36
  ],
  "layers": [
    4,
    2,
    3,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm bóng. Đỉnh cần tới là 60. Bóng lên ba nấc rồi xuống đủ ba nấc. Thẻ giữ độ cao lớn nhất và so với đỉnh.",
    "call": "Bạn đo độ cao lớn nhất",
    "alt": 4
  }
});
